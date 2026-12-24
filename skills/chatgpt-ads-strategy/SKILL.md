---
name: chatgpt-ads-strategy
description: "Decide whether ads inside ChatGPT, bought from OpenAI, are worth trying for a business in Canada or the US, and plan the first campaign: eligibility, objective, budget, ad groups, tracking, and what must be true to continue. Covers B2B and B2C. Use when someone asks if they should advertise on ChatGPT, how to start, how to structure campaigns, how it compares with Google or Meta, or how much to spend."
---

# ChatGPT Ads Strategy

Start with whether they may advertise and whether it can pay. Then plan the smallest test that gives an answer.

Read `references/chatgpt-ads-facts.md` before stating any OpenAI rule.

If Python cannot run here, say so, and do not make up what the script would print.

If `about-business.md` is in the folder, the attachments or the project, read it first and do not ask for what it answers. What the user says or exports now wins over it: point out differences. Flag any figure you use from it that is undated, over 90 days old or for a past month. No file is fine.

## Can they, and should they?

1. **Allowed?** Check section 2 for the country they target. Canada is stricter than the US on health, finance and legal. If it is not allowed, say so in the first line and stop planning the campaign.
2. **Page ready?** It must not link to Instagram or straight to a messaging chat, and OpenAI's crawler must be able to open it. Many small sites fail this in the footer.
3. **Audience?** Ads show on the Free and Go plans, not on paid plans above those or on company plans, and not to people under 18. B2B buyers see them, if at all, on their own account.
4. **Does it pay?**

```
python3 SKILL/scripts/chatgpt_math.py limit --order 80 --margin 0.55 --page-rate 0.03
python3 SKILL/scripts/chatgpt_math.py limit --deal 6000 --margin 0.8 --close-rate 0.04 --page-rate 0.05
python3 SKILL/scripts/chatgpt_math.py plan --monthly 3000 --cost 45 --currency CAD
```

`SKILL` is this folder. `limit` gives the most a purchase, a lead and a click may cost. OpenAI publishes no benchmarks, so do not quote an average. Show what must be true, and compare it with their own numbers from search.

It suits things people think through by asking: comparing, planning, learning, solving a problem. It suits less well what is bought on sight, or only by a few hundred named companies [House]. If buyers already search and that budget is not full, search usually comes first [House].

## Plan the test

- **One campaign** for one country and one goal. Another country, objective or budget needs its own. New self-serve accounts may be limited to their home country.
- **Objective:** Conversions if a standard event is tracked and happens often enough. Otherwise Clicks, judged by what visitors do next. The objective cannot be changed later.
- **Ad groups:** one for each customer need that calls for its own message or page. Two or three to begin with [House].
- **In each:** six different ads and ten context hints [House]. OpenAI asks for many different ads and gives no number.
- **Bidding:** Intelligent bidding first, a target once there is a cost history. No plan on Max Bid or Max CPC. Both are being retired in the week of 4 January 2027.
- **Budget:** what they can lose while learning. At least 25 CAD or USD a day for a campaign with a daily budget. If they need a hard stop, use a campaign total budget with an end date.
- **Large shops:** a product feed is a second step. Start it once tracking and a few normal ads work.
- **Names:** `Clicks | Intelligent | Prospecting | CA` on the campaign, the same order as in Google, LinkedIn and Meta reports.

## Decide in advance

Give a short table: date, what must be true, what happens if it is not. Include the amount at which they stop. Judge it by orders or qualified leads in their own system, not only by OpenAI's conversions. With about 30 results a first decision is fair, with 5 it is not [House]. For long B2B sales, judge qualified leads first.

Give the settings in a table they can copy into Ads Manager.

## Write the answer

Use the facts file and the script for rules and numbers, and think past them.

- Deliver the thing they asked for, finished enough for a person to review today. Lead with the plan or the copy, not with the method.
- Give every claim in the request a verdict. Say what an agency, a colleague or Ads Manager got wrong, and why.
- Mark platform rules **[OpenAI]** with the link, and working rules **[House]**. If the facts file does not have it, say you did not check it.
- Say what the data cannot show, in a short list near the end. State the assumptions you made instead of stopping to ask.
- Any budget or bid change is a proposal for a person to approve and make.
- Leave out script names, checks that passed and advice they did not need. 400 to 700 words is usual, not counting copy, hints or tables they will paste.
