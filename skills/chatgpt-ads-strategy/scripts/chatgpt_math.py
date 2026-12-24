"""Budget, target and comparison maths for ChatGPT Ads. Standard library only.

  python3 chatgpt_math.py limit --order 80 --margin 0.55 [--repeat 1.3] [--page-rate 0.03]
  python3 chatgpt_math.py limit --deal 6000 --margin 0.8 --close-rate 0.04 [--lead-cost 40] [--page-rate 0.05]
  python3 chatgpt_math.py plan --monthly 3000 --cost 45 [--currency CAD]
  python3 chatgpt_math.py read report.csv [--target 40] [--days 30] [--by "campaign name"]
  python3 chatgpt_math.py compare --a-spend 900 --a-results 31 --b-spend 880 --b-results 19
  python3 chatgpt_math.py pace --budget 3000 --spent 1400 --day 14 --days 31 [--daily 100]

It only prints numbers. It never connects to an account or changes a budget.

Edit the copy in shared/, then run ./sync-shared.sh.
"""
import argparse
import csv
import math
import sys

DAY_MOST = 2       # OpenAI: one day can cost twice the daily budget
WEEK_MOST = 7      # OpenAI: a week, Sunday to Saturday, at most seven times
LEAST_DAILY = 25   # OpenAI: lowest daily budget, the same number in CAD and USD
JUDGE_AT = 30      # house rule: results to wait for before a decision
DAYS_IN_MONTH = 30.4

COLUMNS = {  # the words Ads Manager uses on screen, and close variants
    "campaign": ("campaign name", "campaign"),
    "adgroup": ("ad group name", "ad group", "adgroup"),
    "ad": ("ad name", "ad"),
    "spend": ("spend", "amount spent", "cost"),
    "impressions": ("impressions",),
    "clicks": ("clicks",),
    "results": ("conversions", "results"),
    "click_results": ("click-through conversions",),
}


class InputError(ValueError):
    pass


def poisson_cdf(k, mean):
    if k < 0:
        return 0.0
    if mean <= 0:
        return 1.0
    return min(1.0, math.fsum(math.exp(i * math.log(mean) - mean - math.lgamma(i + 1))
                              for i in range(int(k) + 1)))


def solve(fn, low, high):
    """Find x where fn falls to zero. fn must be decreasing."""
    for _ in range(100):
        mid = (low + high) / 2
        low, high = (mid, high) if fn(mid) > 0 else (low, mid)
    return (low + high) / 2


def result_range(k, level=0.90):
    """Exact Poisson range for the true number of results behind a count of k."""
    tail, top = (1 - level) / 2, k + 10 * math.sqrt(k + 1) + 20
    high = solve(lambda m: poisson_cdf(k, m) - tail, 0, top)
    low = 0.0 if k == 0 else solve(lambda m: poisson_cdf(k - 1, m) - (1 - tail), 0, top)
    return low, high


def cost_range(spend, k):
    low, high = result_range(k)
    return spend / high, (spend / low if low > 0 else math.inf)


def compare(spend_a, res_a, spend_b, res_b):
    """Chance of a gap this large if both had the same true cost per result (two sided)."""
    n, share = res_a + res_b, spend_a / (spend_a + spend_b)
    if n == 0:
        return 1.0
    logs = [math.lgamma(n + 1) - math.lgamma(i + 1) - math.lgamma(n - i + 1)
            + i * math.log(share) + (n - i) * math.log(1 - share) for i in range(n + 1)]
    seen = logs[res_a]
    return min(1.0, math.fsum(math.exp(x) for x in logs if x <= seen + 1e-9))


def limit(args):
    if (args.order is None) == (args.deal is None):
        raise InputError("give either --order (a shop) or --deal with --close-rate (leads)")
    if not 0 < args.margin <= 1:
        raise InputError("--margin is a share, such as 0.55 for 55%")
    if args.order is not None:
        profit = args.order * args.margin * args.repeat
        print(f"Profit before ads per customer: {profit:.2f}")
        print(f"Break-even cost per purchase: {profit:.2f}")
        print(f"Break-even ROAS on the first order: {1 / (args.margin * args.repeat):.2f}")
        if args.repeat != 1:
            print(f"  counts {args.repeat} orders per customer. On first orders alone it is {1 / args.margin:.2f}")
    else:
        if not args.close_rate or not 0 < args.close_rate <= 1:
            raise InputError("--deal needs --close-rate as a share, such as 0.04")
        per_lead = args.deal * args.margin * args.close_rate - args.lead_cost
        print(f"Profit before ads per lead: {args.deal * args.margin * args.close_rate:.2f}")
        if args.lead_cost:
            print(f"After {args.lead_cost:.2f} of sales time per lead: {per_lead:.2f}")
        if per_lead <= 0:
            print("No cost per lead can pay at this close rate.")
            return
        print(f"Break-even cost per lead: {per_lead:.2f}")
        for part, share in (("half", 2), ("a third", 3)):
            worse = args.deal * args.margin * args.close_rate / share - args.lead_cost
            print(f"  if {part} as many close: {worse:.2f}" if worse > 0 else f"  if {part} as many close: no cost can pay")
    if args.page_rate:
        if args.page_rate > 1:
            raise InputError("--page-rate is a share, such as 0.03 for 3%")
        most = profit if args.order is not None else per_lead
        print(f"Break-even cost per click if {args.page_rate:.1%} of visitors convert: {most * args.page_rate:.2f}")
    print("At break-even the ads make no profit, so set the target below it.")


def plan(args):
    if (args.monthly is None) == (args.daily is None):
        raise InputError("give either --monthly or --daily")
    daily = args.daily if args.daily is not None else args.monthly / DAYS_IN_MONTH
    monthly = daily * DAYS_IN_MONTH / args.cost
    print(f"Daily budget: {daily:.2f} {args.currency}   Expected results at {args.cost:.2f} each: {daily * 7 / args.cost:.1f} a week, {monthly:.0f} a month")
    print(f"Most OpenAI can spend: {daily * DAY_MOST:.2f} in one day, {daily * WEEK_MOST:.2f} from Sunday to Saturday")
    if daily < LEAST_DAILY:
        print(f"Too low: a campaign with a daily budget needs at least {LEAST_DAILY} {args.currency} a day, about {LEAST_DAILY * DAYS_IN_MONTH:.0f} a month")
    else:
        print(f"Campaigns that can each have the lowest daily budget: {int(daily // LEAST_DAILY)}. Fewer is usually better")
    if args.cost > daily:
        print(f"A target of {args.cost:.2f} needs a daily budget of at least {args.cost:.2f} in that campaign")
    days = JUDGE_AT * args.cost / daily
    print(f"Days until about {JUDGE_AT} results, enough for a first decision [house rule]: {days:.0f}, for {JUDGE_AT * args.cost:.0f} {args.currency}")
    print("The cost per result is your assumption. OpenAI publishes no benchmarks.")


def number(text):
    clean = "".join(c for c in str(text or "") if c.isdigit() or c in ".-")
    if clean in ("", "-", "."):
        return 0.0
    try:
        return float(clean)
    except ValueError:
        raise InputError(f"cannot read the number {text!r}. Export with a dot for decimals")


def load(path):
    try:
        with open(path, encoding="utf-8-sig", newline="") as handle:
            rows = list(csv.DictReader(handle))
    except OSError as error:
        raise InputError(f"cannot open {path}: {error.strerror}")
    except UnicodeDecodeError:
        raise InputError(f"{path} is not UTF-8. Save it again as CSV UTF-8")
    if not rows:
        raise InputError("the file has no rows")
    found = {}
    for key, names in COLUMNS.items():
        for name in names:
            match = [h for h in rows[0] if h and h.lower().split(" (")[0].replace("_", " ").strip() == name]
            if match:
                found[key] = match[0]
                break
    return rows, found


def read(args):
    rows, found = load(args.file)
    heads = ", ".join(h for h in rows[0] if h)
    if args.by:
        by = next((h for h in rows[0] if h and h.lower() == args.by.lower()), None)
        if not by:
            raise InputError(f"no column {args.by!r}. Found: {heads}")
        levels, label = [by], by
    else:
        level = next((k for k in ("ad", "adgroup", "campaign") if k in found), None)
        if not level:
            raise InputError(f"no campaign, ad group or ad name column. Say which one with --by. Found: {heads}")
        levels, label = [found[k] for k in ("campaign", "adgroup", "ad") if k in found], level.replace("adgroup", "ad group")
    for key in ("spend", "clicks"):
        if key not in found:
            raise InputError(f"no {key} column. Found: {heads}")
    fields = [k for k in ("spend", "impressions", "clicks", "results", "click_results") if k in found]
    totals = {}
    for row in rows:
        name = tuple((row.get(h) or "").strip() for h in levels)
        if not name[-1] or name[-1].lower() in ("total", "totals"):
            continue
        entry = totals.setdefault(name, dict.fromkeys(fields, 0.0))
        for key in fields:
            entry[key] += number(row[found[key]])
    if not totals:
        raise InputError("no row has a name")
    total = {k: sum(e[k] for e in totals.values()) for k in fields}
    print(f"{len(totals)} rows by {label}. Ranges are 90% ranges.")
    for name, entry in sorted(totals.items(), key=lambda x: -x[1]["spend"]) + [(("Total",), total)]:
        spend, clicks = entry["spend"], entry["clicks"]
        line = f"- {' > '.join(name)}: spent {spend:.2f}"
        if entry.get("impressions"):
            line += f", {clicks / entry['impressions']:.2%} click rate, {spend / entry['impressions'] * 1000:.2f} per 1,000 views"
        line += f", {clicks:.0f} clicks" + (f" at {spend / clicks:.2f}" if clicks else "")
        if "results" in entry:
            k = int(round(entry["results"]))
            low, high = cost_range(spend, k)
            top = "no upper limit" if math.isinf(high) else f"{high:.2f}"
            line += f", {k} conversions" + (f" at {spend / k:.2f}" if k else "")
            if spend:
                line += f" (range {low:.2f} to {top})"
            if "click_results" in entry and k:
                line += f", {entry['click_results']:.0f} of them after a click"
            if args.target and spend:
                line += ", " + ("clearly over target" if low > args.target else "clearly under target" if high < args.target
                                else "too close or too little data to call against target")
        print(line)
    if args.days:
        print(f"Average over {args.days} days: {total['spend'] / args.days:.2f} a day")
    if "results" not in found:
        print("No conversions column, so this shows traffic and not sales.")
    elif "click_results" not in found:
        print("With the 1-day view window on, Conversions includes people who did not click. Add the Click-through conversions column to see the split.")
    print("Spend arrives 7 to 8 hours late and conversions 24 to 48 hours late. Leave out the last two days.")


def show_compare(args):
    if min(args.a_spend, args.b_spend) <= 0 or min(args.a_results, args.b_results) < 0:
        raise InputError("spend must be above zero and results cannot be negative")
    for name, spend, k in (("A", args.a_spend, args.a_results), ("B", args.b_spend, args.b_results)):
        low, high = cost_range(spend, k)
        cost = f"{spend / k:.2f}" if k else "no results"
        top = "no upper limit" if math.isinf(high) else f"{high:.2f}"
        print(f"{name}: cost per result {cost}, 90% range {low:.2f} to {top}")
    p = compare(args.a_spend, args.a_results, args.b_spend, args.b_results)
    print(f"Chance of a gap this large from luck alone: {p:.1%}")
    print("Reading: " + ("unlikely to be luck." if p < 0.05 else "could be luck. Do not call a winner."))
    print("OpenAI chooses who sees each ad, so the two groups were not the same people. Treat this as a hint, not a test.")


def pace(args):
    if not 1 <= args.day < args.days:
        raise InputError("--day is the last full day in the period and must be below --days")
    left_days, left = args.days - args.day, args.budget - args.spent
    average = args.spent / args.day
    daily = args.daily or average
    end = args.spent + daily * left_days
    print(f"Spent {args.spent:.2f} of {args.budget:.2f} ({args.spent / args.budget:.0%}) with {args.day / args.days:.0%} of the period gone")
    print(f"Average so far: {average:.2f} a day. At {daily:.2f} a day it ends at {end:.2f}, {end - args.budget:+.2f} against budget")
    if left <= 0:
        print("The budget is already used up. Any more spend is over budget.")
        return
    need = left / left_days
    print(f"To land on budget: {need:.2f} a day for the {left_days} days left, {need / daily - 1:+.0%}")
    print(f"At that daily budget OpenAI may spend up to {need * DAY_MOST:.2f} on one day")
    if args.daily and average < args.daily * 0.9:
        print(f"Spend is running at {average / args.daily:.0%} of the current daily budget. If something else holds spend back, a higher budget will not fix it.")
    if need < LEAST_DAILY:
        print(f"That is under the lowest daily budget of {LEAST_DAILY} CAD or USD. Pause on some days, or end early")
    print("A person decides on and makes any budget change.")


def positive(text):
    value = float(text)
    if not value > 0 or math.isinf(value):
        raise argparse.ArgumentTypeError("must be above zero")
    return value


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    c = sub.add_parser("limit", help="the most a purchase or lead can cost")
    c.add_argument("--order", type=positive), c.add_argument("--deal", type=positive)
    c.add_argument("--margin", type=positive, required=True, help="share left after costs, before ads")
    c.add_argument("--repeat", type=positive, default=1, help="orders per customer in the time you can wait")
    c.add_argument("--close-rate", type=positive), c.add_argument("--lead-cost", type=float, default=0)
    c.add_argument("--page-rate", type=positive, help="share of visitors who buy or become a lead")
    c.set_defaults(run=limit)
    c = sub.add_parser("plan", help="what a budget can support")
    c.add_argument("--monthly", type=positive), c.add_argument("--daily", type=positive)
    c.add_argument("--cost", type=positive, required=True, help="cost per result")
    c.add_argument("--currency", choices=("CAD", "USD"), default="USD")
    c.set_defaults(run=plan)
    c = sub.add_parser("read", help="read an Ads Manager export")
    c.add_argument("file"), c.add_argument("--target", type=positive), c.add_argument("--days", type=int), c.add_argument("--by", help="column to group by")
    c.set_defaults(run=read)
    c = sub.add_parser("compare", help="is one really cheaper?")
    for side in "ab":
        c.add_argument(f"--{side}-spend", type=float, required=True)
        c.add_argument(f"--{side}-results", type=int, required=True)
    c.set_defaults(run=show_compare)
    c = sub.add_parser("pace", help="will spend land on budget?")
    c.add_argument("--budget", type=positive, required=True), c.add_argument("--spent", type=positive, required=True)
    c.add_argument("--day", type=int, required=True, help="full days gone"), c.add_argument("--days", type=int, required=True)
    c.add_argument("--daily", type=positive, help="current daily budget")
    c.set_defaults(run=pace)
    args = parser.parse_args()
    try:
        args.run(args)
    except InputError as error:
        sys.exit(f"Error: {error}")


if __name__ == "__main__":
    main()
