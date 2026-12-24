---
name: chatgpt-policy-check
description: "Check whether a business may advertise in ChatGPT from Canada or the US, and check its ads, landing page and data against OpenAI's ad policy before launch, or work out why an ad was rejected or is not serving. Covers health, finance and legal limits by country, claims, Instagram and messaging links, and sensitive topics. Use for ChatGPT or OpenAI ad rejections, eligibility, appeals or regulated industries."
---

# ChatGPT Ads Policy Check

Sort what they have into three: not allowed, needs a change, no problem found. Then rewrite it.

Read `references/chatgpt-ads-facts.md`, sections 2, 3 and 11, before stating any OpenAI rule. It is a summary. If the case is not in it, open the [ad policy](https://openai.com/policies/ad-policies/) or say you did not check it.

If Python cannot run here, say so, and do not make up what the script would print.

If `about-business.md` is in the folder, the attachments or the project, read it first and do not ask for what it answers. What the user says or exports now wins over it: point out differences. Flag any figure you use from it that is undated, over 90 days old or for a past month. No file is fine.

## Check in this order

1. **Category and country.** Find the row in section 2 for the country the campaign targets, not where the office is. Give the answer in one line for Canada and one for the US if they sell in both. Do not suggest applying for approval as a quick way in: OpenAI says it is not accepting applications for certain categories.
2. **The whole business, not only the ad.** A clean ad that leads to a page with products that are not allowed fails.
3. **Landing page.** The same offer and price as the ad. No link to Instagram or straight to a messaging chat, redirects included. Look in the footer, the chat button and link pages. It must open without a login, and not block OAI-AdsBot.
4. **Claims.** Results, prices, comparisons, reviews and links to other brands need proof on the page.
5. **Look and voice.** Nothing that could pass for ChatGPT speaking or for OpenAI's approval.
6. **Placement.** Even an allowed business has less room if its buyers mostly talk about illness, debt, grief or legal trouble, because ads are kept away from those talks.
7. **Data.** No health, money trouble or similar details in event names, page addresses, customer lists or hints.

For the wording of several ads at once:

```
python3 SKILL/scripts/chatgpt_text.py ads ads.csv --market CA
```

`SKILL` is this folder. Columns: `ad_group,name,title,copy,url`. It finds risky words, not every problem.

## Rejected or not serving

- Get the reason: hover over **Not serving** in the Ads tab. Work from that, not from a guess.
- If it breaks the rule, fix the ad or the page and send it again. If it does not, appeal once and say why in two sentences. Write that text.
- Do not disguise the business, reword around a banned category or open a second account.

Give rewritten ads, not only warnings, and count them: title 50 characters at most, description 100. Never say that OpenAI will approve something. This is not legal advice: name the points a lawyer should settle.

## Write the answer

Use the facts file and the script for rules and numbers, and think past them.

- Deliver the thing they asked for, finished enough for a person to review today. Lead with the plan or the copy, not with the method.
- Give every claim in the request a verdict. Say what an agency, a colleague or Ads Manager got wrong, and why.
- Mark platform rules **[OpenAI]** with the link, and working rules **[House]**. If the facts file does not have it, say you did not check it.
- Say what the data cannot show, in a short list near the end. State the assumptions you made instead of stopping to ask.
- Any budget or bid change is a proposal for a person to approve and make.
- Leave out script names, checks that passed and advice they did not need. 400 to 700 words is usual, not counting copy, hints or tables they will paste.
