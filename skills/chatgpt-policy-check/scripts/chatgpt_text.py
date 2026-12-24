"""Check ChatGPT ad copy and context hints against OpenAI's limits. Standard library only.

  python3 chatgpt_text.py ads ads.csv [--facts facts.txt] [--market CA]
  python3 chatgpt_text.py hints hints.csv [--ads ads.csv] [--facts facts.txt] [--keep old_hints.csv]

ads.csv    columns: ad_group, name, title, copy, url
hints.csv  columns: ad_group, hint
facts.txt  what the business can prove: its page, price list or about-business.md as plain text.
           Every number in the ads and hints is looked up there.
--keep     the hints already in the account. They are added to the list, because an upload
           replaces every hint in the ad group.

FIX means OpenAI would refuse it, or a rule is broken. READ means a person should look again.
No flag does not mean OpenAI will approve the ad. Nothing is uploaded or changed.

Edit the copy in shared/, then run ./sync-shared.sh.
"""
import argparse
import csv
import json
import re
import sys
import unicodedata
from urllib.parse import parse_qs, urlsplit

LIMITS = {"title": (3, 50, 16, 24), "copy": (1, 100, 32, 48)}  # OpenAI: least, most, aim from, aim to
URL_MOST = 2048
HINTS_MOST = 2000
SHORT_HINT = 4    # words, house rule. OpenAI gives no length
LONG_HINT = 25    # words, house rule
ALIKE = 0.6       # house rule: share of words two texts have in common

BANNED_HOSTS = ("instagram.com", "instagr.am", "wa.me", "whatsapp.com", "m.me", "t.me", "telegram.me", "discord.gg", "ig.me")
CLAIMS = re.compile(r"\b(guaranteed?|100%|risk[- ]free|miracle|instant(?:ly)?|overnight|best|cheapest|lowest|#1|number one|"
                    r"no\. ?1|leading|top[- ]rated|award[- ]winning|garantie?s?|meilleure?s?)(?!\w)", re.I)
HEALTH = re.compile(r"\b(cures?|heals?|treats?|detox\w*|weight loss|lose weight|anxiety|depression|diabetes|pain relief|boosts? immunity)\b", re.I)
IMITATES = re.compile(r"\b(chatgpt|openai|gpt|as an ai|i recommend|i suggest|based on your (?:chat|conversation|question)|sponsored answer)\b", re.I)
GENERIC = re.compile(r"\b(learn more|click here|shop now|buy now|sign up today|look no further|take .{1,20} to the next level|"
                     r"unlock|elevate|supercharge|game[- ]chang\w+)\b", re.I)
GAP = re.compile(r"\[[^\]]+\]|\bTBC\b|\bXX+\b|lorem ipsum", re.I)
COMMAND = re.compile(r"^(target|exclude|reach|do not|don't|never)\b(?!-)|\b(show|display|serve|run) (this|the|my|our|these)? ?(ads?|only)\b"
                     r"|\bonly (to|for) (people|users|men|women|anyone)\b|\bnot for (people|users)\b", re.I)
QUESTION = re.compile(r"\?|^(how|what|which|where|why|should|can|is|are|do|does|i|i'm|we|my|help me|looking for)\b(?!-)", re.I)
PRIVATE = re.compile(r"\b(diabet\w*|depress\w*|anxiety|adhd|cancer|disab\w+|infertil\w*|bankrupt\w*|in debt|christians?|muslims?|jewish|hindus?|"
                     r"gay|lesbian|transgender|immigrants?|divorced|grieving|widow\w*)\b", re.I)
NUMBER = re.compile(r"\d+(?:[.,\u00a0\u202f]\d+)*")
STOP = set("a an the and or for of to in on with your you that who is are it from by at as les des une pour avec dans sur vos votre".split())


class InputError(ValueError):
    pass


def clean(text):
    """One form per letter, so an accent counts as one character."""
    return unicodedata.normalize("NFC", (text or "").strip())


def words(text):
    return [w for w in re.findall(r"[^\W_]+(?:['\u2019][^\W_]+)?", clean(text).lower())]


def alike(a, b):
    x, y = set(words(a)) - STOP, set(words(b)) - STOP
    return len(x & y) / len(x | y) if x | y else 0.0


def numbers(text):
    """Numbers in one shape: 1,200 and 1 200 become 1200, and 19,99 becomes 19.99."""
    found = {}
    for raw in NUMBER.findall(clean(text)):
        plain = re.sub(r"[\u00a0\u202f]", "", raw)
        if re.fullmatch(r"\d{1,3}(,\d{3})+(\.\d+)?", plain):
            plain = plain.replace(",", "")
        plain = plain.replace(",", ".")
        if re.fullmatch(r"\d+\.\d+", plain):
            plain = plain.rstrip("0").rstrip(".")
        found[plain] = raw
    return found


def load(path, need):
    try:
        with open(path, encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            rows = [{(k or "").strip().lower(): v for k, v in row.items()} for row in reader]
            heads = [h.strip().lower() for h in reader.fieldnames or []]
    except OSError as error:
        raise InputError(f"cannot open {path}: {error.strerror}")
    except UnicodeDecodeError:
        raise InputError(f"{path} is not UTF-8. Save it again as CSV UTF-8")
    missing = [n for n in need if n not in heads]
    if missing:
        raise InputError(f"{path} needs the columns {', '.join(need)}. Missing: {', '.join(missing)}")
    if any(None in row.values() or "" in row for row in rows):
        raise InputError(f"{path} has a row with too few or too many cells. Put text that contains a comma in quotes")
    if not rows:
        raise InputError(f"{path} has no rows")
    return rows


def read_facts(path):
    if not path:
        return None
    try:
        with open(path, encoding="utf-8-sig") as handle:
            return numbers(handle.read())
    except OSError as error:
        raise InputError(f"cannot open {path}: {error.strerror}")


def unproven(text, facts):
    if facts is None:
        return []
    return [raw for plain, raw in numbers(text).items() if plain not in facts]


def host_is_banned(url):
    host = (urlsplit(url).hostname or "").lower()
    return any(host == b or host.endswith("." + b) for b in BANNED_HOSTS)


def check_url(url):
    out = []
    try:
        parts = urlsplit(url)
        host = parts.hostname
    except ValueError:
        return [("FIX", "the address cannot be read")]
    if parts.scheme not in ("http", "https") or not host or " " in url:
        return [("FIX", "the address must start with https:// and have no spaces")]
    if len(url) > URL_MOST:
        out.append(("FIX", f"the address has {len(url)} characters, {URL_MOST} is the most"))
    elif len(url) > 500:
        out.append(("READ", f"the address has {len(url)} characters. OpenAI says a very long one can stop an ad serving"))
    if host_is_banned(url):
        out.append(("FIX", "the ad may not lead to Instagram or straight to a chat"))
    if parts.path in ("", "/"):
        out.append(("READ", "leads to a homepage. OpenAI advises the exact product or service page"))
    if "utm_source" not in parse_qs(parts.query):
        out.append(("READ", "no utm_source, so other reports cannot tell these visits apart"))
    return out


def check_ads(args):
    rows, facts = load(args.file, ("ad_group", "title", "copy")), read_facts(args.facts)
    fixes = reads = 0
    seen = []
    for index, row in enumerate(rows, 1):
        name = clean(row.get("name")) or f"ad {index}"
        title, copy, url = clean(row["title"]), clean(row["copy"]), clean(row.get("url"))
        notes, sizes = [], []
        for field, text in (("title", title), ("copy", copy)):
            least, most, low, high = LIMITS[field]
            size = len(text)
            sizes.append(f"{field} {size} characters, {len(words(text))} words")
            if size < least:
                notes.append(("FIX", f"the {field} is empty or too short"))
                continue
            if size > most:
                notes.append(("FIX", f"the {field} is {size - most} over the limit of {most}"))
            elif not low <= size <= high:
                notes.append(("READ", f"the {field} is outside OpenAI's advice of {low} to {high}"))
            if "\n" in text:
                notes.append(("FIX", f"the {field} has a line break"))
            for pattern, kind, why in (
                    (GAP, "FIX", "is a gap to fill in"),
                    (IMITATES, "READ", "could look like ChatGPT speaking, or like OpenAI's approval"),
                    (CLAIMS, "READ", "needs proof on the landing page"),
                    (HEALTH, "READ", "may be a health claim. Outside the US most health ads are not allowed" if args.market == "CA"
                     else "may be a health claim. Check the category first"),
                    (PRIVATE, "READ", "touches something private about the reader"),
                    (GENERIC, "READ", "is generic. OpenAI asks for the practical value")):
                for match in pattern.finditer(text):
                    notes.append((kind, f"{field}: \"{match[0]}\" {why}"))
            for raw in unproven(text, facts):
                notes.append(("FIX", f"{field}: the number {raw} is not in the facts"))
        if title and copy and alike(title, copy) >= 0.5:
            notes.append(("READ", "the copy repeats the title instead of adding something"))
        notes += check_url(url) if url else [("FIX", "no landing page address")]
        for other, group, old_title, old_copy in seen:
            if (title.lower(), copy.lower()) == (old_title.lower(), old_copy.lower()):
                notes.append(("FIX" if group == row["ad_group"] else "READ", f"the same words as {other}"))
            elif group == row["ad_group"] and alike(f"{title} {copy}", f"{old_title} {old_copy}") >= ALIKE:
                notes.append(("READ", f"close to {other}. Give it a different angle"))
        seen.append((name, row["ad_group"], title, copy))
        print(f"{name}: {'; '.join(sizes)}{'' if notes else '. No flags'}")
        for kind, note in notes:
            print(f"  {kind}  {note}")
        fixes += sum(k == "FIX" for k, _ in notes)
        reads += sum(k == "READ" for k, _ in notes)
    print(f"Ads: {len(rows)}. Ad groups: {len({r['ad_group'] for r in rows})}. To fix: {fixes}. To read again: {reads}.")
    if facts is None:
        print("Numbers were not checked. Give the business's own page or price list with --facts.")
    return 1 if fixes else 0


def check_hint(hint, facts):
    notes, count = [], len(words(hint))
    parts = [p for p in re.split(r"[,;|]", hint) if p.strip()]
    if not hint:
        return [("FIX", "empty")]
    if COMMAND.search(hint):
        notes.append(("FIX", "reads as an instruction. Hints cannot target or exclude. Describe the offer, and set the limit in the campaign"))
    if len(parts) >= 3 and sum(len(words(p)) <= 3 for p in parts) >= len(parts) - 1:
        notes.append(("FIX", "is a list of keywords. Write one clear phrase"))
    elif count < SHORT_HINT:
        notes.append(("READ", f"{count} words. Say what it is, who it helps or when"))
    if QUESTION.search(hint):
        notes.append(("READ", "sounds like the customer talking. Say what you offer and who or when it helps"))
    if count > LONG_HINT:
        notes.append(("READ", f"{count} words. Keep one idea in each hint"))
    if GAP.search(hint):
        notes.append(("FIX", "has a gap to fill in"))
    for match in PRIVATE.finditer(hint):
        notes.append(("READ", f"\"{match[0]}\" is sensitive. Ads are not placed next to sensitive talks"))
    for match in CLAIMS.finditer(hint):
        notes.append(("READ", f"\"{match[0]}\" is praise or a claim. Use a detail instead"))
    for raw in unproven(hint, facts):
        notes.append(("FIX", f"the number {raw} is not in the facts"))
    return notes


def check_hints(args):
    rows, facts = load(args.file, ("ad_group", "hint")), read_facts(args.facts)
    kept = load(args.keep, ("ad_group", "hint")) if args.keep else []
    ads = load(args.ads, ("ad_group", "title", "copy")) if args.ads else []
    groups = {}
    for row, old in [(r, True) for r in kept] + [(r, False) for r in rows]:
        groups.setdefault(clean(row["ad_group"]), []).append((clean(row["hint"]), old))
    ad_groups = {clean(a["ad_group"]) for a in ads}
    fixes = reads = 0
    for group, hints in groups.items():
        final, notes_all = [], []
        for hint, old in hints:
            notes = check_hint(hint, facts)
            same = next((h for h in final if h.lower() == hint.lower()), None)
            if same:
                if not old:
                    print(f"{group}: \"{hint}\" is there already, left out")
                continue
            near = next((h for h in final if alike(h, hint) >= ALIKE), None)
            if near:
                notes.append(("READ", f"close to \"{near}\""))
            for ad in ads:
                if clean(ad["ad_group"]) == group and alike(hint, f"{ad['title']} {ad['copy']}") >= ALIKE:
                    notes.append(("READ", f"says what the ad already says ({clean(ad['title'])})"))
                    break
            final.append(hint)
            if notes:
                notes_all.append((hint, old, notes))
        if len(final) > HINTS_MOST:
            notes_all.append((f"{len(final)} hints", False, [("FIX", f"{HINTS_MOST} is the most for an ad group")]))
        if ads and group not in ad_groups:
            notes_all.append((group, False, [("FIX", "no ad has this ad group name")]))
        print(f"{group}: {len(final)} hints{'' if notes_all else '. No flags'}")
        for hint, old, notes in notes_all:
            for kind, note in notes:
                print(f"  {kind}  \"{hint}\"{' (already in the account)' if old else ''}: {note}")
                fixes, reads = fixes + (kind == "FIX"), reads + (kind == "READ")
        if any(kind == "FIX" for _, _, notes in notes_all for kind, _ in notes):
            print("  Not ready to paste. Fix these first, then run it again for the list")
        else:
            print("  Paste as the complete list:")
            print("  " + json.dumps(final, ensure_ascii=False))
    for group in sorted(ad_groups - set(groups)):
        print(f"{group}: has ads and no hints")
        reads += 1
    print(f"To fix: {fixes}. To read again: {reads}.")
    if not args.keep:
        print("An upload replaces every hint already in the ad group. If it has some, run again with --keep.")
    if facts is None:
        print("Numbers were not checked. Give the business's own page or price list with --facts.")
    return 1 if fixes else 0


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    c = sub.add_parser("ads", help="check titles, copy and addresses")
    c.add_argument("file"), c.add_argument("--facts"), c.add_argument("--market", choices=("CA", "US"))
    c.set_defaults(run=check_ads)
    c = sub.add_parser("hints", help="check context hints and print the list to paste")
    c.add_argument("file"), c.add_argument("--ads"), c.add_argument("--facts"), c.add_argument("--keep")
    c.set_defaults(run=check_hints)
    args = parser.parse_args()
    try:
        sys.exit(args.run(args))
    except InputError as error:
        sys.exit(f"Error: {error}")


if __name__ == "__main__":
    main()
