---
name: chatgpt-conversion-tracking
description: "Set up or repair conversion tracking for ChatGPT Ads: the OpenAI Pixel, Conversions API, the oppref click ID, standard events, values, consent, UTM tags and Google Analytics, and explain why OpenAI's conversions differ from the shop, the CRM or GA4. Use for missing, doubled or late ChatGPT ad conversions, for a tracking plan to give a developer, or before starting a Conversions campaign."
---

# ChatGPT Conversion Tracking

Make one important action count once, with the right value. Then explain the gap that remains.

Read `references/chatgpt-ads-facts.md`, sections 9, 10 and 12, before stating any OpenAI rule.

If `about-business.md` is in the folder, the attachments or the project, read it first and do not ask for what it answers. What the user says or exports now wins over it: point out differences. Flag any figure you use from it that is undated, over 90 days old or for a past month. No file is fine.

## Setting it up

Write a table they can hand to a developer: event, when it fires, value and currency, where the event ID comes from, sent by Pixel, Conversions API or both, and the test that proves it.

- **One action per campaign goal,** using a standard event. Custom events cannot be a goal. Shop: `order_created`. Leads: `lead_created` or `appointment_scheduled`.
- **Fire it from the confirmed order or saved form,** not from a page people can reload.
- **Pixel and Conversions API together** need the same Pixel ID, event name and event ID, or the action counts twice.
- **Values are in cents:** 129.99 is `12999`. Check this first when revenue looks 100 times too low.
- **Click ID:** redirects, cookie banners and form pages must keep `oppref` in the address. For the Conversions API, their own site must save it and send it.
- **Consent:** agree with their privacy adviser when the Pixel may measure. Then follow section 9.
- **Links:** `utm_source=chatgpt&utm_medium=paid_ai&utm_campaign=idea014` is a sensible pattern [House]. Use whatever their reports already expect. `references/campaign-id.md` explains the idea ID, so one idea can be followed from ad to CRM.
- **Shopify and HubSpot** have their own connections. Check section 6 for the country first.
- **Test** with the Pixel's test tool in Ads Manager, then one real order or lead found in both systems.

## When the numbers disagree

They will never match exactly. Find the part of the gap that is wrong.

| What you see | Look at |
|-|-|
| OpenAI about double | Pixel and API without the same event ID, or an event on a page people reload |
| OpenAI above, not double | The 1-day view window counts people who did not click. Several channels claim one order |
| OpenAI above **all** orders | Always a fault. Attribution cannot create orders |
| OpenAI below | Consent, blocked scripts, a lost `oppref`, late or refused server events |
| Missing for the last two days | Normal. Conversions take 24 to 48 hours |
| Days do not line up | OpenAI dates a sale to the ad click or view, the shop to the sale |
| Visits in analytics, no clicks in Ads Manager | OpenAI's review crawler opens the page with its tags |
| Clicks in Ads Manager, no visits | Consent, a slow page, a redirect that drops the tags |

Compare by event ID or order ID for one day before changing anything. Say how large each cause is when the data allows it. A reported conversion is not proof that the ad caused the sale.

## Write the answer

Use the facts file and the script for rules and numbers, and think past them.

- Deliver the thing they asked for, finished enough for a person to review today. Lead with the plan or the copy, not with the method.
- Give every claim in the request a verdict. Say what an agency, a colleague or Ads Manager got wrong, and why.
- Mark platform rules **[OpenAI]** with the link, and working rules **[House]**. If the facts file does not have it, say you did not check it.
- Say what the data cannot show, in a short list near the end. State the assumptions you made instead of stopping to ask.
- Any budget or bid change is a proposal for a person to approve and make.
- Leave out script names, checks that passed and advice they did not need. 400 to 700 words is usual, not counting copy, hints or tables they will paste.
