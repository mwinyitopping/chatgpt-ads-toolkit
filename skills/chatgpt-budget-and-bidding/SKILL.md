---
name: chatgpt-budget-and-bidding
description: "Set budgets, bids and targets for ChatGPT Ads, with the maths: the most a purchase, lead or click may cost, daily or total budget, Intelligent bidding, Target CPC or Target CPA, pacing to the end of the month, scaling, and moving off Max Bid and Max CPC before they retire in January 2027. Use for any question about ChatGPT or OpenAI ads budget, bidding, cost, pacing, overspend or a campaign that will not spend."
---

# ChatGPT Budget and Bidding

Give one setting and one number, checked against what a customer is worth.

Read `references/chatgpt-ads-facts.md`, sections 7, 8, 11 and 13, before stating any OpenAI rule.

If Python cannot run here, say so, and do not make up what the script would print.

If `about-business.md` is in the folder, the attachments or the project, read it first and do not ask for what it answers. What the user says or exports now wins over it: point out differences. Flag any figure you use from it that is undated, over 90 days old or for a past month. No file is fine.

## Get the numbers

```
python3 SKILL/scripts/chatgpt_math.py limit --order 80 --margin 0.55 --page-rate 0.03
python3 SKILL/scripts/chatgpt_math.py plan --monthly 3000 --cost 45 --currency CAD
python3 SKILL/scripts/chatgpt_math.py pace --budget 3000 --spent 1400 --day 14 --days 31 --daily 100
```

`SKILL` is this folder. `limit` gives the most a result and a click may cost. `plan` gives results per week and the most OpenAI can spend in a day and a week. `pace` says where the month will end and the daily amount that lands on budget. Work in the account's currency.

## Choose

- **Intelligent bidding** to start, or when the full budget should be spent.
- **Target CPA or Target CPC** when there is a cost history and a limit. Start near their own recent average, then move in small steps. It is an average, not a cap. Set far too low, it holds back spend.
- **Max Bid or Max CPC still running?** Both retire in the week of 4 January 2027. Give the campaign list, the replacement for each, and a date before that week. The start value is the recent average cost, not the old maximum.
- **Daily budget** for something that keeps running. **Campaign total budget** with an end date when they must not go over an amount.
- The daily budget must be at least 25 CAD or USD, and at least as high as every target in the campaign, paused ad groups included.

## Too much or too little spend

- **Double the daily budget in one day** is allowed. Judge the week, Sunday to Saturday, against seven times the daily amount.
- **Stopped before the week ends:** the weekly allowance may be used up.
- **No spend:** work through section 11 from the top. A higher bid does not fix a rejected ad, a blocked page or a country the account cannot use.
- Today's spend is not complete. It arrives 7 to 8 hours late.

## Scale

- Judge a raise on the **extra** results: extra spend divided by extra results.
- Change one thing, then wait at least 7 days and leave out the last two, because conversions arrive late [House].
- If a target holds spend back, more budget does nothing. Move the target, or add ads and ad groups for other needs.
- Give one forecast and one amount to type in, for a person to approve. If cost is already near the limit, ending under budget is the better result.

## Write the answer

Use the facts file and the script for rules and numbers, and think past them.

- Deliver the thing they asked for, finished enough for a person to review today. Lead with the plan or the copy, not with the method.
- Give every claim in the request a verdict. Say what an agency, a colleague or Ads Manager got wrong, and why.
- Mark platform rules **[OpenAI]** with the link, and working rules **[House]**. If the facts file does not have it, say you did not check it.
- Say what the data cannot show, in a short list near the end. State the assumptions you made instead of stopping to ask.
- Any budget or bid change is a proposal for a person to approve and make.
- Leave out script names, checks that passed and advice they did not need. 400 to 700 words is usual, not counting copy, hints or tables they will paste.
