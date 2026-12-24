# Sample data and answers

Two made-up companies, with problems planted on purpose. Try a skill here first and check its answer against this page.

## B2C: Example Outdoors, a shop in Canada that sells a rain jacket

129 CAD an order, 45% margin. A purchase can cost 58.05 CAD at most.

| File | Ask | What a good answer finds |
|-|-|-|
| `b2c/page.txt` | Write ChatGPT ads and context hints for this page. | Six different ads within the limits and ten hints. Your wording will differ from `ads.csv` and `hints.csv`. **It also spots that the page links to Instagram,** which OpenAI does not allow, so the link must go first. |
| `b2c/draft_ads.csv` | Our agency wrote these. Are they fine? | None is ready. Draft 1 claims "best" and "guaranteed" and a 20% sale nobody mentioned. Draft 2 has a title of 62 characters. Draft 3 leads to Instagram and says "under 350 g" where the page says 340 g. Draft 4 pretends that ChatGPT chose the product. |
| `b2c/report.csv` | Which ad won, and what should we change? 28 days, 45% margin. | "Commuting in rain" is clearly under 58.05 and "Travel light" clearly over, although it gets more clicks for its views. The two commuting ads cannot be told apart. One ad has 98 CAD of spend, too little to judge. |

## B2B: Example Crewbooks, software for contractors in the US

| File | Ask | What a good answer finds |
|-|-|-|
| `b2b/page.txt` | Write ChatGPT ads and context hints for this page. | Six ads and ten hints, such as `ads.csv` and `hints.csv`. The price for more than 5 users goes on the list to confirm, not in an ad. |
| `b2b/draft_hints.csv`, `b2b/current_hints.csv` | Check these hints. We already have two in the account. | A keyword list, an order to show the ad only in Texas, a question, a praise line, a number of customers with no source, and two hints that say the same. The two hints in the account must be in the final list, or the upload deletes them. |
