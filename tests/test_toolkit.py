"""Run with: python3 tests/test_toolkit.py"""
import csv
import math
import random
import re
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT / "shared"))
import chatgpt_math as cm  # noqa: E402
import chatgpt_text as ct  # noqa: E402


def run(script, *args):
    return subprocess.run([sys.executable, str(ROOT / f"shared/chatgpt_{script}.py"), *map(str, args)],
                          capture_output=True, text=True, encoding="utf-8")


def file(text, suffix=".csv"):
    with tempfile.NamedTemporaryFile("w", suffix=suffix, delete=False, encoding="utf-8") as handle:
        handle.write(text)
    return handle.name


def ads(*rows, facts=None, market=None):
    with tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False, encoding="utf-8", newline="") as handle:
        csv.writer(handle).writerows([("ad_group", "name", "title", "copy", "url"), *rows])
    extra = (["--facts", file(facts, ".txt")] if facts is not None else []) + (["--market", market] if market else [])
    return run("text", "ads", handle.name, *extra)


def hint_notes(text, facts=None):
    return " ".join(f"{k} {n}" for k, n in ct.check_hint(text, facts))


URL = "https://example.com/p?utm_source=chatgpt"


class Ads(unittest.TestCase):
    def test_limits_are_exact(self):
        for title, copy, bad in ((50, 100, False), (51, 100, True), (50, 101, True), (3, 1, False), (2, 40, True)):
            out = ads(("g", "a", "t" * title, "c" * copy, URL))
            self.assertEqual(out.returncode, int(bad), (title, copy, out.stdout))
        self.assertIn("1 over the limit of 50", ads(("g", "a", "t" * 51, "c", URL)).stdout)

    def test_counts_letters_not_bytes(self):
        out = ads(("g", "a", "Imperme\u0301able et leger", "Un manteau pour l\u2019été à Montréal, tout simple", URL)).stdout
        self.assertIn("title 20 characters, 3 words", out)

    def test_advice_range_is_not_a_fix(self):
        out = ads(("g", "a", "t" * 30, "c" * 60, URL))
        self.assertEqual(out.returncode, 0)
        self.assertEqual(out.stdout.count("outside OpenAI's advice"), 2)

    def test_numbers_must_be_in_the_facts(self):
        facts = "Costs 1,200 CAD. Rated 4.50 by 38 buyers. Livraison : 19,99 $"
        self.assertEqual(ads(("g", "a", "From 1200 CAD a year", "Rated 4.5 by 38. Delivery 19.99", URL), facts=facts).returncode, 0)
        out = ads(("g", "a", "Trusted by 380 shops", "A plain and useful line of copy", URL), facts=facts).stdout
        self.assertIn("the number 380 is not in the facts", out)

    def test_pages(self):
        for url in ("http://instagram.com/x", "https://www.instagram.com/x", "https://wa.me/1555", "example.com", "", "https://e.com/" + "a" * 2048):
            self.assertIn("FIX", ads(("g", "a", "A clear enough title", "A plain and useful line of copy", url)).stdout, url)
        self.assertNotIn("FIX", ads(("g", "a", "A clear enough title", "A plain and useful line of copy", "https://notinstagram.com/x")).stdout)

    def test_repeats(self):
        out = ads(("g", "a", "Rain jacket for bikes", "Folds into its own pocket", URL), ("g", "b", "Rain jacket for bikes", "Folds into its own pocket", URL)).stdout
        self.assertIn("the same words as a", out)
        self.assertIn("close to a", ads(("g", "a", "Rain jacket for bikes", "Folds into its own pocket", URL),
                                        ("g", "b", "Bike rain jacket", "It folds into its own pocket", URL)).stdout)

    def test_wording(self):
        out = ads(("g", "a", "ChatGPT picks us", "Guaranteed. Shop now, [offer]", URL)).stdout
        for text in ("ChatGPT speaking", "needs proof", "is generic", "gap to fill in"):
            self.assertIn(text, out)
        self.assertIn("Outside the US", ads(("g", "a", "Weight loss made easy", "Plans for busy people at home", URL), market="CA").stdout)


class Hints(unittest.TestCase):
    def test_openai_examples_pass(self):
        """OpenAI's own good examples, read 24 December 2026, must not be flagged."""
        for hint in ("Cushioned everyday running shoes for beginners training for their first 5K",
                     "Bookkeeping software for growing retailers that need to reconcile online and in-store sales",
                     "Residential plumbing services available in Chicago", "Lightweight trail running shoes for rocky terrain",
                     "Water-resistant footwear for wet-weather hiking", "breathable running shoes for training in warm weather"):
            self.assertEqual(hint_notes(hint), "", hint)

    def test_ordinary_words_are_not_orders(self):
        for hint in ("Display cabinets for people who collect models",
                     "Shoes for runners who want to avoid pain in the knees", "Block paving for driveways that flood"):
            self.assertNotIn("instruction", hint_notes(hint), hint)

    def test_wrong_kinds(self):
        for hint, why in (("Show this ad only to people in Chicago", "instruction"), ("Target women in Toronto", "instruction"),
                          ("Do not show to students", "instruction"), ("shoes, running, trail, 5K", "keywords"), ("Shoes", "1 words"),
                          ("Which shoes should I buy for a 5K?", "customer talking"), ("The best shoes for a first race", "praise"),
                          ("Meal kits for people with diabetes", "sensitive")):
            self.assertIn(why, hint_notes(hint), hint)
        self.assertIn("5000 is not in the facts", hint_notes("Shoes worn by 5000 runners in the rain", {}))

    def test_list_keeps_old_hints_and_drops_repeats(self):
        new = file("ad_group,hint\nA,Trail shoes for wet and rocky paths\nA,TRAIL shoes for wet and rocky paths\n")
        old = file("ad_group,hint\nA,Road shoes for a first long race\n")
        out = run("text", "hints", new, "--keep", old).stdout
        self.assertIn('["Road shoes for a first long race", "Trail shoes for wet and rocky paths"]', out)
        self.assertIn("run again with --keep", run("text", "hints", new).stdout)

    def test_no_list_until_fixed(self):
        out = run("text", "hints", file("ad_group,hint\nA,Show this ad only to runners\n"))
        self.assertEqual(out.returncode, 1)
        self.assertIn("Not ready to paste", out.stdout)

    def test_names_must_match_the_ads(self):
        out = run("text", "hints", file("ad_group,hint\nB,Trail shoes for wet and rocky paths\n"), "--ads",
                  file("ad_group,title,copy\nA,Some title,Some copy\n")).stdout
        self.assertIn("no ad has this ad group name", out)
        self.assertIn("A: has ads and no hints", out)


class Maths(unittest.TestCase):
    def test_exact_poisson_range(self):
        # Published exact 90% limits for a count of 10, and for zero
        low, high = cm.result_range(10)
        self.assertAlmostEqual(low, 5.425, 2)
        self.assertAlmostEqual(high, 16.962, 2)
        self.assertAlmostEqual(cm.result_range(0)[1], -math.log(0.05), 3)

    def test_compare(self):
        self.assertAlmostEqual(cm.compare(100, 5, 100, 5), 1.0)
        self.assertAlmostEqual(cm.compare(100, 0, 100, 6), 2 / 64)
        rng, hits = random.Random(3), 0
        for _ in range(1000):
            a = sum(rng.random() < 0.5 for _ in range(60))
            hits += cm.compare(1, a, 1, 60 - a) < 0.05
        self.assertLess(hits / 1000, 0.06)

    def test_limits(self):
        out = run("math", "limit", "--order", 80, "--margin", .55, "--page-rate", .03).stdout
        self.assertIn("Break-even cost per purchase: 44.00", out)
        self.assertIn("visitors convert: 1.32", out)
        out = run("math", "limit", "--deal", 6000, "--margin", .8, "--close-rate", .04, "--lead-cost", 40).stdout
        self.assertIn("Break-even cost per lead: 152.00", out)

    def test_plan(self):
        out = run("math", "plan", "--daily", 100, "--cost", 10).stdout
        self.assertIn("70.0 a week", out)
        self.assertIn("200.00 in one day, 700.00", out)
        self.assertIn("lowest daily budget: 4", out)
        self.assertIn("Too low", run("math", "plan", "--daily", 24.99, "--cost", 10, "--currency", "CAD").stdout)
        self.assertNotIn("Too low", run("math", "plan", "--daily", 25, "--cost", 10).stdout)
        self.assertIn("at least 45.00 in that campaign", run("math", "plan", "--daily", 30, "--cost", 45).stdout)

    def test_pace(self):
        out = run("math", "pace", "--budget", 3000, "--spent", 1400, "--day", 14, "--days", 31, "--daily", 100).stdout
        self.assertIn("ends at 3100.00", out)
        self.assertIn("94.12 a day for the 17 days left, -6%", out)
        self.assertIn("188.24 on one day", out)

    def test_read(self):
        out = run("math", "read", ROOT / "examples/b2c/report.csv", "--target", 58.05, "--days", 28).stdout
        self.assertEqual(out.count("clearly over target"), 1)
        self.assertEqual(out.count("clearly under target"), 1)
        self.assertIn("Total: spent 3458.00", out)
        for text in ("a,b\n1,2\n", "Campaign name,Clicks\nA,1\n", ""):
            bad = run("math", "read", file(text))
            self.assertNotEqual(bad.returncode, 0)
            self.assertIn("Error:", bad.stderr)


class Package(unittest.TestCase):
    def skills(self):
        return sorted(p for p in ROOT.glob("skills/*/SKILL.md"))

    def test_skills_are_complete(self):
        lines = set()
        for path in self.skills():
            text = path.read_text(encoding="utf-8")
            self.assertTrue(text.startswith(f"---\nname: {path.parent.name}\n"), path)
            self.assertRegex(text, r'\ndescription: "[^"]{1,1024}"\n', path)
            self.assertLess(len(text), 20000, path)
            if path.parent.name == "business-setup":
                self.assertEqual([p.name for p in path.parent.iterdir()], ["SKILL.md"])
                continue
            for script in re.findall(r"SKILL/(scripts/\w+\.py)", text):
                self.assertTrue((path.parent / script).exists(), f"{path}: {script}")
            found = [line for line in text.split("\n") if "about-business.md" in line]
            self.assertEqual(len(found), 1, path)
            self.assertLess(text.index(found[0]), text.index("\n## "), path)
            lines.add(found[0])
        self.assertEqual(len(lines), 1)

    def test_shared_copies_match(self):
        for path in ROOT.glob("skills/*/*/*"):
            if path.is_file():
                self.assertEqual(path.read_bytes(), (ROOT / "shared" / path.name).read_bytes(), path)

    def test_commands_in_the_skills_work(self):
        for path in self.skills():
            for line in re.findall(r"^python3 SKILL/scripts/chatgpt_math\.py (.+)$", path.read_text(encoding="utf-8"), re.M):
                if not line.startswith("read"):
                    self.assertEqual(run("math", *line.split()).returncode, 0, line)

    def test_examples(self):
        for folder in ("b2c", "b2b"):
            base = ROOT / "examples" / folder
            for args in (("ads", base / "ads.csv"), ("hints", base / "hints.csv", "--ads", base / "ads.csv")):
                out = run("text", *args, "--facts", base / "page.txt")
                self.assertEqual(out.returncode, 0, out.stdout)
                self.assertIn("To fix: 0. To read again: 0.", out.stdout)

    def test_facts_link_only_to_openai(self):
        text = (ROOT / "shared/chatgpt-ads-facts.md").read_text(encoding="utf-8")
        for host in re.findall(r"\]\(https://([^/)]+)", text):
            self.assertTrue(host.endswith("openai.com"), host)

    def test_downloads_are_current(self):
        self.assertEqual(subprocess.run([sys.executable, str(ROOT / "build-zips.py"), "--check"]).returncode, 0)
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        for path in self.skills():
            name = path.parent.name
            self.assertIn(f"skills/{name}/SKILL.md", readme)
            self.assertIn(f"downloads/{name}.zip", readme)
            with zipfile.ZipFile(ROOT / "downloads/gemini-copilot" / f"{name}.zip") as archive:
                self.assertEqual(archive.read("SKILL.md"), path.read_bytes())

    def test_links_inside_the_repository_work(self):
        for path in (ROOT / "README.md", ROOT / "docs/connectors.md", ROOT / "examples/README.md"):
            text = path.read_text(encoding="utf-8")
            for link in re.findall(r"\]\((?!https?:|#)([^)#]+)", text):
                self.assertTrue((path.parent / link).exists(), f"{path.name}: {link}")
            heads = {re.sub(r"[^\w -]", "", h.lower()).strip().replace(" ", "-") for h in re.findall(r"^#+ (.+)$", text, re.M)}
            for anchor in re.findall(r"(?:\]\(|href=\")#([^)\"]+)", text):
                self.assertIn(anchor, heads, path.name)

    def test_house_style(self):
        for path in ROOT.rglob("*.md"):
            text = re.sub(r"```.*?```|`[^`]*`", "", path.read_text(encoding="utf-8"), flags=re.S)
            self.assertNotRegex(text, "\u2014|\u2013| -- ", str(path))


if __name__ == "__main__":
    unittest.main()
