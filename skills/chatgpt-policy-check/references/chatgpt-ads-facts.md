# ChatGPT Ads facts, for Canada and the United States

Every fact comes from OpenAI's own pages, read on 24 December 2026. ChatGPT Ads is in beta and changes often. If a decision depends on a fact and this date is more than 30 days old, open the link again.

Contents: [1 Who and where](#1-who-and-where) · [2 Canada and US eligibility](#2-canada-and-us-eligibility) · [3 Policy](#3-policy-for-every-ad) · [4 Ad specs](#4-ad-specs) · [5 Context hints](#5-context-hints) · [6 Structure and targeting](#6-structure-and-targeting) · [7 Budgets](#7-budgets) · [8 Bidding](#8-bidding) · [9 Tracking](#9-tracking) · [10 Reporting](#10-reporting) · [11 Not delivering](#11-not-delivering) · [12 Where OpenAI's pages disagree](#12-where-openais-pages-disagree) · [13 Dates ahead](#13-dates-ahead)

## 1. Who and where

- **Self-service Ads Manager is available in Canada and in the United States.** The legal entity that advertises and is billed must be based in a listed country. [Availability](https://help.openai.com/en/articles/20001245-ads-manager-availability-by-country)
- **Who sees ads:** people on the Free and Go plans, and some who are not logged in. Not Plus, Pro, Business, Enterprise or Edu, and not accounts identified as under 18. Free users can also choose an ad-free version with lower limits. [Privacy and controls](https://help.openai.com/en/articles/20001047-ads-and-privacy-controls-in-chatgpt)
- **Where:** below a ChatGPT answer, labelled as an ad. Ads do not change the answers. Advertisers never see chats. Not in Temporary Chats.
- **How an ad is picked:** expected relevance and outcomes. Signals include the current conversation, the landing page, title, copy, context hints and, if the person allows personalization, some signals from their wider ChatGPT use. Bids count too. [Overview](https://help.openai.com/en/articles/20001207-chatgpt-ads-overview-for-advertisers)
- **A new self-serve account may only be able to advertise in its home country.** So a new Canadian account may be limited to Canada, and a US one to the US. OpenAI does not say how much spend or history lifts this. [Campaigns](https://help.openai.com/en/articles/20001210-creating-campaigns-for-chatgpt-ads)
- **Country, currency and time zone cannot be changed after the account is created.** [Account setup](https://help.openai.com/en/articles/20001213-setting-up-your-ads-manager-account)
- **Businesses only,** sole proprietors included. [Onboarding](https://help.openai.com/en/articles/20001534-troubleshooting-onboarding-and-policy-issues-in-ads-manager)
- **An ad made during signup can go live, and cost money, as soon as it passes review.** Pause the campaign if they are not ready.
- **No benchmarks.** OpenAI says there are none across advertisers, industries or campaign types. Do not quote an average click rate or cost as fact. [FAQ](https://help.openai.com/en/articles/20001220-chatgpt-ads-faq-for-advertisers)

## 2. Canada and US eligibility

From OpenAI's [eligibility table](https://help.openai.com/en/articles/20001534-troubleshooting-onboarding-and-policy-issues-in-ads-manager). Its second column is "All Other Countries", which includes Canada. OpenAI applies it to the countries a campaign targets. "Approved only" means select approved advertisers. OpenAI says it is **not accepting applications** for approval in certain categories.

| Category | United States | Canada |
|-|-|-|
| **Health** | | |
| Disease awareness, without advocacy | Allowed | Not allowed |
| Minimally invasive cosmetic procedures | Allowed | Not allowed |
| Consumer medical devices, wearables, apps | Allowed | Not allowed |
| Dietary supplements | Allowed | Not allowed |
| Menstrual, pregnancy, delivery, postpartum products | Allowed | Not allowed |
| Health software and infrastructure | Allowed | Allowed |
| Health insurance; hospitals and urgent care; medical testing and diagnosis | Approved only | Not allowed |
| Over-the-counter medicines, pregnancy tests, telehealth, prescription medicines, online pharmacies, medical procedures, sexual health | Not allowed | Not allowed |
| **Finance** | | |
| Deposit accounts; insurance other than health; auto loans and leasing | Allowed | Approved only |
| Credit cards; mortgages; investing, brokerage, robo-advisers | Approved only | Approved only |
| Personal loans; buy now, pay later; payments and remittances; financial planning; credit monitoring; cryptocurrency | Approved only | Not allowed |
| Credit repair, debt relief, private student loan refinancing, earned wage access, payday loans | Not allowed | Not allowed |
| Financial software | Allowed | Allowed |
| **Legal** | | |
| Legal services | Allowed if licensed to practise in the US | Not allowed |

- The [ad policy](https://openai.com/policies/ad-policies/) (version 1.8, updated 21 December 2026) also lists **dental** and **vision** services as health categories it may approve in the US case by case. It says health ads outside the US are generally prohibited.
- "Allowed" still means review, and OpenAI may ask for proof of a licence.
- Allowed in both without approval, if there is no medical or financial offer: fitness equipment, wellness products without medical claims, budgeting apps, financial education, legal education.

## 3. Policy for every ad

Source: [ad policy](https://openai.com/policies/ad-policies/), 21 December 2026.

**Not allowed anywhere:** dating and adult; alcohol over 0.5% ABV, tobacco, vaping, nicotine; gambling and cash-prize games; cannabis, THC, psychedelics; counterfeits; political ads and ads from government bodies; one specific job or home listing (a platform with listings is fine if the ad and page show no specific one); unsupported health claims, diet pills, detox, health coaching; credit repair and debt settlement; weapons. The first focus is consumer goods, local services, travel and entertainment, digital products and education.

**Rules for the ad and the page**

- True, provable and the same offer in both. No made-up claims about price, results, affiliation or comparisons.
- Must not look or sound like ChatGPT, or suggest that OpenAI approves the business.
- **The landing page may not link to Instagram, or straight to a messaging chat or group, redirects included.** A reviewable website may offer messaging as a contact option. This catches many small business sites, so check the page footer and any chat button.
- A lead generator must say clearly, before asking for details, that another business provides the service.
- Review covers title, copy, image and landing page. OpenAI's review crawler, OAI-AdsBot, must be able to open the page. OpenAI also recommends allowing OAI-SearchBot. [Crawlers](https://help.openai.com/en/articles/20001243-allowing-openai-web-crawlers-to-access-your-ad-landing-pages)

**Where ads are not placed:** sensitive health, legal or money problems, mental health distress, grief or relationship distress, politics, current disasters, alcohol, gambling, weapons and similar. Routine questions, such as how to file a tax return, can still carry ads. So a business whose buyers mostly talk about a hard moment has less room, even if its ad is approved.

**Rejected?** Hover over **Not serving** in the Ads tab for the reason. Fix the ad and resubmit, or use the appeal option if the rule does not apply. Do not appeal the same decision twice.

## 4. Ad specs

| Part | Most | Aim for | Source |
|-|-|-|-|
| **Title** | 50 characters, at least 3 | 16 to 24 characters | [Overview](https://help.openai.com/en/articles/20001207-chatgpt-ads-overview-for-advertisers), [API](https://developers.openai.com/ads/campaign-management) |
| **Copy** (description) | 100 characters | 32 to 48 characters | same |
| **Landing page address** | 2,048 characters, tracking included | short: OpenAI says a very long address can stop an ad serving | [API](https://developers.openai.com/ads/campaign-management), [Troubleshooting](https://help.openai.com/en/articles/20001217-troubleshooting-ads-manager) |
| **Image, single** | one, square 1:1 | 1200 x 1200 px | Overview |
| **Image, several** (open beta) | 4 to 6, all square | 1200 x 1200 px | [Ads](https://help.openai.com/en/articles/20001212-creating-ads-in-ads-manager) |
| **Image, wide 16:9** | still rolling out | 1200 x 675 px | Overview |

- **The limits are characters, not words.** OpenAI does not say what counts, so count everything: spaces, punctuation and symbols. 16 to 24 characters is about 3 to 5 words; 32 to 48 is about 6 to 9.
- PNG or JPG. In bulk upload, square and no larger than 1200 x 1200, at a public address that opens the image itself.
- One title, one copy and one page per ad, also with several images. **Learn more** is the only button for several images.
- OpenAI's advice: say what it is, who it is for and when it helps; no catchy line or generic call to action; the copy adds something the title does not say; a "high volume and diverse set" of ads per offer, each with a different angle (**no number is given**); link to the exact product page, not the homepage.
- **Creative enhancements are on by default** for self-serve campaigns since 30 October 2026. OpenAI may rewrite titles and copy, resize images, choose another page on the site and **translate** the ad, without showing each version. The advertiser is responsible for those versions. Turn them off under **Manage settings** when wording is regulated, approved by a lawyer, or must stay in one language. [Enhancements](https://help.openai.com/en/articles/20001614-creative-enhancements-for-chatgpt-ads), [Ad Tools Terms](https://openai.com/policies/ad-tools-terms/)

## 5. Context hints

Source: [Writing context hints](https://help.openai.com/en/articles/20001521-writing-context-hints-for-chatgpt-ads), [Targeting](https://developers.openai.com/ads/campaign-targeting).

- Set on the **ad group**. They tell OpenAI more about the product, who it helps and when it is useful.
- **Not keywords and not targeting.** They do not guarantee a conversation, and cannot limit place, time or people.
- A good hint is **additional** (not already obvious from the ad or page), **specific**, **relevant** and **accurate**. A detail from the page is still useful when the hint ties it to a need.
- One clear phrase about one idea, not a list of keywords. It can answer What, Who or When. It need not answer all three.
- OpenAI's example: "Cushioned everyday running shoes for beginners training for their first 5K".
- Wrong: "Show this ad only to people in Chicago". Right: "Residential plumbing services available in Chicago", with the place set in campaign targeting.
- Up to 2,000 per ad group. OpenAI says there is no need to fill it, and gives **no length limit and no ideal number**. The three examples in its hint guide have 11 to 13 words.
- In bulk upload they are a JSON list: `["hint one", "hint two"]`. **An upload or API update replaces the whole list,** so always send the old ones you keep as well. [Bulk checklist](https://help.openai.com/en/articles/20001218-schema-checklist-for-bulk-campaign-uploads-in-ads-manager)
- Update them when price, features, stock or service area change.
- **No negative keywords for everyone.** "Negative Phrases" exist only for qualifying advertisers.

## 6. Structure and targeting

- **Campaign:** objective, budget, dates, places, platforms, customer lists. **Ad group:** one product, theme or customer need, with its bid and context hints. OpenAI says to split ad groups when they need a different message or landing page, and gives no ideal number. **Ad:** title, copy, image, page.
- **Objectives:** Views (pay per 1,000 impressions), Clicks (pay per valid click), Conversions (aims at one event, but you **never pay per conversion**).
- The objective, the billing option and the conversion event cannot be changed later. A new campaign is needed. A total budget can become a daily one, not the other way round.
- **Places:** countries, states or regions, cities, markets and postal codes where available. Search the place in campaign setup to see what exists. To reach only one country, include it. Excluding others is not enough. Product feed campaigns: see section 12.
- **Platforms:** Android app, Android web, desktop web, iOS app, iOS web.
- **Customer lists:** 25,000 **matched** people to include a list or adjust bids for it, and OpenAI recommends 100,000. Any size to exclude. First-party data only, never bought lists. No health, money trouble, religion, race, politics or children's data. [Custom audiences](https://help.openai.com/en/articles/20001346-setting-up-custom-audiences-for-chatgpt-ads), [Ad Tools Terms](https://openai.com/policies/ad-tools-terms/), [Advertising Terms](https://openai.com/policies/advertising-terms/)
- **Product feeds** suit shops with many products. OpenAI says feed ads have been among its strongest performers, without numbers. [Feeds](https://help.openai.com/en/articles/20001268-creating-campaigns-from-product-feeds-in-ads-manager)
- **Shopify app:** open to Shopify customers in the US. OpenAI says other countries follow "shortly", so a Canadian shop should check first. [Shopify](https://help.openai.com/en/articles/20001523-setting-up-chatgpt-ads-for-shopify)
- **HubSpot** connects wherever ChatGPT Ads is available. [HubSpot](https://help.openai.com/en/articles/20001522-setting-up-chatgpt-ads-in-hubspot)

## 7. Budgets

Source: [daily budgets](https://help.openai.com/en/articles/20001413-daily-budgets-and-spending-limits-for-chatgpt-ads), [campaigns](https://help.openai.com/en/articles/20001210-creating-campaigns-for-chatgpt-ads), [pacing](https://help.openai.com/en/articles/20001515-budget-pacing-for-chatgpt-ads-campaigns).

- **Lowest daily budget: 25 CAD or 25 USD,** by billing currency.
- **A daily budget is an average.** One day can cost twice the amount. A week, Sunday to Saturday in the account's time zone, at most seven times. A campaign that uses its week early can stop until Sunday.
- After a change in the middle of the week, the weekly limit is counted afresh for the days left.
- **A campaign total budget** is the stricter control. Set an end date, or it is paced over 60 days.
- The daily budget must be at least as high as every Target CPA, Target CPC or fixed bid in the campaign, paused ad groups included.
- **Billing:** a card is charged after ads run, each time a payment threshold is reached and at month end. The threshold is not a spending cap. An account-wide daily limit exists only for invoiced accounts. [Billing](https://help.openai.com/en/articles/20001216-billing-and-payments-for-chatgpt-ads)

## 8. Bidding

Source: [bidding](https://help.openai.com/en/articles/20001634-bidding-strategies-and-pricing-for-chatgpt-ads).

| Strategy | For | What it does |
|-|-|-|
| **Intelligent bidding** (before: Maximize results) | Clicks or Conversions | Sets bids by itself to get the most from the budget. No cost promise. The usual default |
| **Target CPC** | Clicks | Aims for an average cost per click |
| **Target CPA** | Conversions | Aims for an average cost per conversion |
| **Max Bid, Max CPC** | Old campaigns | A ceiling on each bid. **Both retire in the week of 4 January 2027** |

- Targets are averages, not caps. Real averages can end higher or lower.
- A target far below today's cost does not buy cheaper results. It holds back delivery. OpenAI: start from your own recent average.
- OpenAI's only starting number is 3 to 5 USD for a manual maximum CPC, the option that is being retired. OpenAI gives no recommended Target CPA.
- Conversion campaigns need tracking that works first, and one **standard** event. Custom events cannot be a goal.

## 9. Tracking

Source: [measuring conversions](https://help.openai.com/en/articles/20001409-measuring-conversions-for-chatgpt-ads), [Pixel](https://developers.openai.com/ads/measurement-pixel), [Conversions API](https://developers.openai.com/ads/conversions-api), [events](https://developers.openai.com/ads/supported-events).

- **OpenAI Pixel** sends events from the browser. **Conversions API** sends them from the server. Use both for important events, with the **same Pixel ID, event name and event ID**, so one is dropped.
- **`oppref`** is the click ID, added to the page address. The Pixel reads it and keeps it 30 days in a first-party cookie, `__oppref`. The Conversions API does not: your site must save it and send it. Redirects must keep it. [Click IDs](https://developers.openai.com/ads/conversions-api/preserve-click-ids)
- **Standard events:** `page_viewed`, `contents_viewed`, `items_added`, `checkout_started`, `order_created`, `lead_created`, `registration_completed`, `appointment_scheduled`, `trial_started`, `subscription_created`. `app_installed` and `app_opened` only through the Conversions API.
- **Amounts are whole numbers in cents:** 129.99 is `12999`, with `currency` `CAD` or `USD`.
- Server events must arrive within 7 days, with the real time of the action. One bad event fails the whole batch.
- **Consent:** the Pixel measures by default. Where consent is needed, set `oaiq("consent", false)` before `init`, and `true` after the visitor agrees. Automatic matching, which hashes details from forms in the browser, is on by default for websites outside Japan, and OpenAI says the switch in Ads Manager is only there for Japanese accounts.
- **Test:** Conversions, Data Sources, the three dots by the Pixel, **Test**. A "fired" tag in Google Tag Manager does not prove that the event arrived.
- **GA4 connection:** in beta, through an account manager. It matches campaigns by `utm_id`. [GA4](https://help.openai.com/en/articles/20001562-connecting-google-analytics-4-to-ads-manager)
- **Address parameters:** fixed UTM tags on each ad, or parameters with `{campaign_id}`, `{ad_group_id}`, `{ad_id}`, `{ad_account_id}`. The most specific level wins: address, ad, ad group, campaign. [Reporting](https://help.openai.com/en/articles/20001214-measuring-campaign-performance-in-ads-manager)
- The review crawler opens pages with the tracking tags, so analytics can show paid visits that nobody paid for.

## 10. Reporting

Source: [measuring performance](https://help.openai.com/en/articles/20001214-measuring-campaign-performance-in-ads-manager).

- Impressions and clicks refresh about every 15 minutes, **spend 7 to 8 hours late, conversions 24 to 48 hours late.** Do not judge the last two days.
- **Windows:** 7, 14 or 30 days after a click; 0 or 1 day after a view. With the 1-day view window, **Conversions includes people who saw the ad and did not click.** Set it to 0 Day to see clicks only.
- By default a conversion is dated to the ad click or view, not to the sale.
- Totals can include modeled (estimated) conversions.
- Windows change the report only, not bidding or billing.
- OpenAI expects its totals to differ from other tools. [Why](https://help.openai.com/en/articles/20001632-comparing-conversion-totals-in-ads-manager-and-other-tools)

## 11. Not delivering

Source: [troubleshooting](https://help.openai.com/en/articles/20001217-troubleshooting-ads-manager). Work from the top. Raising the bid does not fix the first five.

1. Account: verification, billing, brand name change (pauses ads until reviewed).
2. Ad: **Not serving** and its reason. The page blocks the crawler.
3. Campaign: paused, dates, weekly allowance used up.
4. Country: a new account outside its home country, or a category not allowed there.
5. Landing page address too long.
6. Under 24 hours since launch: wait, unless a warning shows.
7. Target or bid too low, places or lists too narrow, or few suitable conversations.
8. Conversion campaign: the event is missing or rare.

## 12. Where OpenAI's pages disagree

| Topic | One page | Another page | What to do |
|-|-|-|-|
| View-through conversions | The Pixel guide says they are **not** in Conversions | Ads Manager help and the Reporting guide say they **are**, with the 1-day window | Hover over the number to see the split |
| Paying per impression for conversions | Help says clicks or impressions, for eligible accounts | The developer guide lists clicks only | Believe your own campaign screen |
| Name of automatic bidding | Intelligent bidding | Maximize results | The same thing |
| Bid limit for conversions | The conversion article still says Bid Cap | The bidding article says Target CPA for new campaigns since 9 November 2026 | Use Target CPA |
| Bid changes by audience | Help shows them with Target CPA | The developer guide allows them only with fixed bids | Check that the option exists before you plan on it |
| Ad groups | 10,000 per campaign | 5,000 per account | Plan for 5,000 |
| Places in product feed campaigns | The campaign article says regions, markets and postal codes | The feed article and developer guide say country only for new campaigns | Plan for country only |
| Menstrual products, wearables, common supplements | The policy says they may be permitted as general wellness, without medical claims | The eligibility table says not allowed outside the US | In Canada, expect a no |

## 13. Dates ahead

| When | What |
|-|-|
| Week of 4 January 2027 | Max Bid and Max CPC retire. Move to Target CPA or Target CPC, or Intelligent bidding, before then |
| 1 January 2027 | The matching fields in the Advertiser API are deprecated |
