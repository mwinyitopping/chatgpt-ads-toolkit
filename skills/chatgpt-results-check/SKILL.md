---
name: chatgpt-results-check
description: "Read a ChatGPT Ads report and say what works, what is luck and what to change: campaigns, ad groups and ads by spend, clicks and conversions with honest ranges, against a target based on profit. Also audits an account and compares ads. Use when someone shares a ChatGPT or OpenAI Ads Manager export, asks which ad or ad group won, why results fell, or what to pause."
---

# ChatGPT Results Check

Say which gaps are real, which may be luck, and the one or two changes that matter most.

Read `references/chatgpt-ads-facts.md`, sections 10 to 12, before stating any OpenAI rule.

If Python cannot run here, say so, and do not make up what the script would print.

If `about-business.md` is in the folder, the attachments or the project, read it first and do not ask for what it answers. What the user says or exports now wins over it: point out differences. Flag any figure you use from it that is undated, over 90 days old or for a past month. No file is fine.

## Get the numbers

```
python3 SKILL/scripts/chatgpt_math.py limit --order 80 --margin 0.55
python3 SKILL/scripts/chatgpt_math.py read report.csv --target 40 --days 28
python3 SKILL/scripts/chatgpt_math.py compare --a-spend 900 --a-results 31 --b-spend 880 --b-results 19
```

`SKILL` is this folder. `read` takes a CSV with the name, spend, clicks and conversions, and gives a 90% range for each cost. If a column is called something else, rename it or use `--by` for the name. Leave out the last two days, because conversions arrive late. No target? Work it out from the margin, or ask for the margin at the end and say what you assumed.

## Read it

1. **Is the count right?** Compare with orders or leads in their own system for the same dates. Check which windows are on. With the 1-day view window, Conversions includes people who did not click.
2. **Total first.** Is the whole campaign above or below the limit? Then ad groups, then ads.
3. **Verdict on each row:** clearly good, clearly bad, or cannot tell yet. A row with spend and no conversions is only bad once its lowest likely cost is over the target.
4. **Ads in one ad group did not get the same people.** OpenAI chooses who sees which. A gap there is a hint, not a test.
5. **Look for the reason** in the need, the ad and the page. A good click rate with no sales points to the page or the promise. Few impressions point to section 11.
6. **Was the ad shown as written?** With creative enhancements on, OpenAI may have changed the words, so the report does not prove which wording won.

Do not quote an average click rate for ChatGPT Ads. OpenAI publishes none.

## Decide

Give at most three changes, in order of money: what, why, and what you expect to see by which date. Prefer moving money away from rows that are clearly bad, and writing new ads for the need that works. Say what to leave alone. If the data is too thin, say how much spend would settle it.

## Write the answer

Use the facts file and the script for rules and numbers, and think past them.

- Deliver the thing they asked for, finished enough for a person to review today. Lead with the plan or the copy, not with the method.
- Give every claim in the request a verdict. Say what an agency, a colleague or Ads Manager got wrong, and why.
- Mark platform rules **[OpenAI]** with the link, and working rules **[House]**. If the facts file does not have it, say you did not check it.
- Say what the data cannot show, in a short list near the end. State the assumptions you made instead of stopping to ask.
- Any budget or bid change is a proposal for a person to approve and make.
- Leave out script names, checks that passed and advice they did not need. 400 to 700 words is usual, not counting copy, hints or tables they will paste.
