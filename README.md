![ChatGPT Ads Toolkit: seven skills for ads inside ChatGPT, in Canada and the US](assets/banner.png)

<p align="center">
  <a href="#the-skills">Skills</a> ·
  <a href="#how-to-use-this">How to use</a> ·
  <a href="#what-comes-out">What comes out</a> ·
  <a href="#can-you-advertise">Can you advertise?</a> ·
  <a href="#dates-to-know">Dates</a> ·
  <a href="#limits">Limits</a>
</p>

# ChatGPT Ads Toolkit

Seven skills that help your AI assistant write, plan and check ads that appear inside ChatGPT. You buy those ads from OpenAI. Give it a web page, a file or two sentences about your business. You get ads and context hints to review, then help with budget, tracking and results. The skills work in Claude, Codex, Copilot and Gemini.

- **It writes, not only advises.** Six different ads and ten context hints for each customer need, from what you give it.
- **It counts.** OpenAI's limits are in characters, not words. A script checks every title and description, and shows both.
- **It does not make things up.** Every number in an ad is looked up in your own facts. What is missing goes on a list for you to confirm.
- **It is made for Canada and the US.** The rules differ a lot between the two for health, finance and legal, so it checks that first.
- **It is sourced.** OpenAI's rules link to OpenAI's own pages, read on 24 December 2026. Our own opinions are labelled.
- **A person approves every change.** The toolkit never connects to your account and never changes a budget.

## The skills

New here? Start with [Business setup](skills/business-setup/SKILL.md). You describe the business once, and every skill below reads it. [How it works](#describe-your-business-once-optional).

| Stage | Skill | Ask | You get |
|-|-|-|-|
| **Plan** | [Strategy](skills/chatgpt-ads-strategy/SKILL.md) | "Should we advertise in ChatGPT with 3,000 a month?" | Yes or no, the most a customer and a click may cost, and a first campaign with dates to judge it |
|  | [Policy check](skills/chatgpt-policy-check/SKILL.md) | "Can a clinic in Toronto run these?" | An answer for each country, and rewritten ads |
|  | [Conversion tracking](skills/chatgpt-conversion-tracking/SKILL.md) | "OpenAI says 40 sales, the shop says 22" | Where the gap comes from, and a table to give a developer |
| **Build** | [Ad copy](skills/chatgpt-ad-copy/SKILL.md) | "Write ads for this page" | Six different ads for each customer need, counted, with an image brief |
|  | [Context hints](skills/chatgpt-context-hints/SKILL.md) | "Write context hints for this page" | Ten hints for each ad group, checked, as a list to paste |
| **Run** | [Budget and bidding](skills/chatgpt-budget-and-bidding/SKILL.md) | "What replaces our Max CPC?" | One setting, one number, and where the month will end |
| **Check** | [Results check](skills/chatgpt-results-check/SKILL.md) | "Which ad won?" | Which gaps are real, which may be luck, and up to three changes |

## How to use this

You do not write code, and you do not need to learn commands. You install it once, then ask questions in plain words.

Pick your app: [Claude](#in-the-claude-app-web-or-desktop), [Claude Code](#in-claude-code), or [Codex, Copilot and Gemini](#in-codex-microsoft-copilot-or-gemini).

### In the Claude app (web or desktop)

Nothing to install on your computer.

1. **Download** [chatgpt-ads-toolkit.zip](https://github.com/mwinyitopping/chatgpt-ads-toolkit/raw/main/downloads/chatgpt-ads-toolkit.zip). Do not unzip it. If your browser unzips it for you (Safari can), zip the folder again.
2. **Let Claude run code.** In Claude, open Settings, then Capabilities, and turn on "Code execution and file creation". Newer versions call it "Create and edit files".
3. **Add the toolkit.** Open [Plugins](https://claude.ai/customize/plugins), click **Add**, then **Upload plugin**, and choose the ZIP. If you see **Customize** in the sidebar, Plugins is inside it.
4. **Start a chat**, paste a page address or attach a file, and ask. For example: "Write ChatGPT ads and context hints for this page. We sell in Canada."

Claude picks the right skill by itself. If it does not, name it: "Use chatgpt-ad-copy."

Claude's help pages say plugins work on every plan. On a Team or Enterprise plan, an owner may have to allow it. [Claude's own instructions](https://support.claude.com/en/articles/12512180-use-skills-in-claude), read on 23 December 2026.

**Only want one skill?** Download it and upload it in the same place. If Claude refuses it there, use Customize, then Skills, then the plus button, then Create skill, then Upload a skill.

[Strategy](https://github.com/mwinyitopping/chatgpt-ads-toolkit/raw/main/downloads/chatgpt-ads-strategy.zip) · [Policy check](https://github.com/mwinyitopping/chatgpt-ads-toolkit/raw/main/downloads/chatgpt-policy-check.zip) · [Conversion tracking](https://github.com/mwinyitopping/chatgpt-ads-toolkit/raw/main/downloads/chatgpt-conversion-tracking.zip) · [Ad copy](https://github.com/mwinyitopping/chatgpt-ads-toolkit/raw/main/downloads/chatgpt-ad-copy.zip) · [Context hints](https://github.com/mwinyitopping/chatgpt-ads-toolkit/raw/main/downloads/chatgpt-context-hints.zip) · [Budget and bidding](https://github.com/mwinyitopping/chatgpt-ads-toolkit/raw/main/downloads/chatgpt-budget-and-bidding.zip) · [Results check](https://github.com/mwinyitopping/chatgpt-ads-toolkit/raw/main/downloads/chatgpt-results-check.zip) · [Business setup](https://github.com/mwinyitopping/chatgpt-ads-toolkit/raw/main/downloads/business-setup.zip)

### In Claude Code

```
/plugin marketplace add mwinyitopping/chatgpt-ads-toolkit
/plugin install chatgpt-ads-toolkit@chatgpt-ads-toolkit
```

This runs on your own computer, so you need Python 3.9 or newer there. Check with `python3 --version`. Then open the folder with your files and ask.

### In Codex, Microsoft Copilot or Gemini

The skills use the open SKILL.md format, which these apps read too. The steps come from each company's own help pages, read on 23 December 2026.

<details>
<summary><b>Codex</b>: the whole toolkit at once</summary>

1. Open a terminal and paste these two lines. They need the [Codex CLI](https://github.com/openai/codex).

   ```
   codex plugin marketplace add mwinyitopping/chatgpt-ads-toolkit
   codex plugin add chatgpt-ads-toolkit@chatgpt-ads-toolkit
   ```

2. Restart Codex or the ChatGPT desktop app.
3. Open the folder with your files and ask. To name a skill, type `$` in the CLI or `@` in the app, then pick it.

The scripts run on your own computer, so you need Python 3.9 or newer. OpenAI says its IDE extension does not support plugins. Sources: [plugins](https://learn.chatgpt.com/docs/plugins), [adding a marketplace](https://developers.openai.com/plugins/build/plugins), [skills](https://learn.chatgpt.com/docs/build-skills).

</details>

<details>
<summary><b>Microsoft Copilot</b>: one skill at a time, Premium only</summary>

1. Download a skill from the list below. Do not unzip it.
2. In Copilot, open **Home**, right-click **Agents**, and choose **More agents**.
3. Open **Add**, choose **Upload skill**, and pick the ZIP.
4. Check the name and description, then save.
5. Start a chat, pick the skill under Agents & Skills, attach your file, and ask.

Microsoft says skills need Microsoft Copilot (Premium). It accepts Python scripts, without internet access. You also need permission to open Agents & Skills, so ask your admin if you do not see it. Sources: [adding skills](https://support.microsoft.com/en-us/microsoft-365-copilot/create-edit-skills-copilot), [what scripts can do](https://learn.microsoft.com/en-us/plugins/build-copilot-chat-skills).

</details>

<details>
<summary><b>Gemini</b>: one skill at a time</summary>

1. Download a skill from the list below. Do not unzip it.
2. On [gemini.google.com](https://gemini.google.com), open **Customize**, then **Skills**.
3. Click **Create**, then **Upload**. Pick the ZIP, click **Open**, then **Upload**.
4. Review it and click **Create**.
5. In a chat, type `/`, pick the skill, attach your file, and ask.

Google says you must be 18 or over and signed in. It says scripts can run, but not ones that need the internet. Sources: [bringing skills from other apps](https://support.google.com/gemini/answer/18977944), [using skills](https://support.google.com/gemini/answer/17094296).

</details>

<details>
<summary><b>Downloads for Copilot and Gemini</b></summary>

These ZIPs hold the same skills as the ones for Claude, packed the way Copilot and Gemini ask for. Start with Business setup and the one or two you need.

[Strategy](https://github.com/mwinyitopping/chatgpt-ads-toolkit/raw/main/downloads/gemini-copilot/chatgpt-ads-strategy.zip) · [Policy check](https://github.com/mwinyitopping/chatgpt-ads-toolkit/raw/main/downloads/gemini-copilot/chatgpt-policy-check.zip) · [Conversion tracking](https://github.com/mwinyitopping/chatgpt-ads-toolkit/raw/main/downloads/gemini-copilot/chatgpt-conversion-tracking.zip) · [Ad copy](https://github.com/mwinyitopping/chatgpt-ads-toolkit/raw/main/downloads/gemini-copilot/chatgpt-ad-copy.zip) · [Context hints](https://github.com/mwinyitopping/chatgpt-ads-toolkit/raw/main/downloads/gemini-copilot/chatgpt-context-hints.zip) · [Budget and bidding](https://github.com/mwinyitopping/chatgpt-ads-toolkit/raw/main/downloads/gemini-copilot/chatgpt-budget-and-bidding.zip) · [Results check](https://github.com/mwinyitopping/chatgpt-ads-toolkit/raw/main/downloads/gemini-copilot/chatgpt-results-check.zip) · [Business setup](https://github.com/mwinyitopping/chatgpt-ads-toolkit/raw/main/downloads/gemini-copilot/business-setup.zip)

</details>

**Check the numbers.** When a skill uses a script, ask: "Did the script run? Paste its raw output." If it did not run, do not rely on the numbers. Attach `about-business.md` to each new chat, unless the app works in your folder.

### Why does it mention Python?

Six of the seven skills come with a small script, written in Python. AI models can miscount letters and slip in statistics. With the script, the same ads and data give the same counts and numbers every time, and anyone can check how.

Your AI app runs it for you. In the Claude app it runs on Claude's side. The scripts work only on the files you give them, need nothing else installed, and never go online.

### What to bring

| For | Bring |
|-|-|
| Ads and context hints | A page address, PDF, screenshot, slides or a short description. Plus the country, and any words you must or must not use |
| Budget and strategy | Your margin, or what a customer is worth, and the monthly amount |
| Results | A CSV export from Ads Manager, and orders or leads from your own system for the same dates |

If the AI cannot open your page, paste its text. Take out names, emails and phone numbers of customers first.

### Describe your business once (optional)

Ask: "Set up my business file." It asks a few questions and writes `about-business.md`, one page with what you sell, your margin, what a customer is worth, your goals, who approves budgets, and examples you liked and rejected. Every skill here reads it, so you do not answer the same questions again. The same file works with [google-ads-toolkit](https://github.com/mwinyitopping/google-ads-toolkit), [linkedin-ads-toolkit](https://github.com/mwinyitopping/linkedin-ads-toolkit), [meta-ads-toolkit](https://github.com/mwinyitopping/meta-ads-toolkit) and [growth-marketing-toolkit](https://github.com/mwinyitopping/growth-marketing-toolkit).

- **In the Claude app,** a file does not follow you to the next chat. Download it, then attach it each time. Or create a [project](https://claude.ai/projects), add the file to its project knowledge, and start your chats there. After a change, replace the old copy. ([Claude's steps](https://support.claude.com/en/articles/9519177-how-can-i-create-and-manage-projects), read on 23 December 2026)
- **In Claude Code,** it stays in your folder. Start Claude in that folder.

What you say in the chat wins over the file, and the skills point out old figures. Keep passwords, customer names and contact details out of it. Anyone you share the file or the project with can read your margins.

### Does it connect to Ads Manager?

No, and it does not have to. You copy the ads in, or fill in OpenAI's bulk upload workbook. OpenAI has its own Ads Manager plugin for ChatGPT and Codex, which can create ads after you confirm. [How to use the two together](docs/connectors.md).

## What comes out

The [examples](examples/) folder has two made-up companies. This one sells a rain jacket in Canada. From [its page](examples/b2c/page.txt), three of the six ads:

| Title | Characters, words | Description | Characters, words |
|-|-|-|-|
| Stay dry on your commute | 24, 5 | Waterproof jacket with taped seams. 129 CAD. | 44, 7 |
| Rain hood fits a helmet | 23, 5 | A light jacket made for wet bike rides. | 39, 8 |
| A jacket we can repair | 22, 5 | Torn your Drizzle? We fix it for 25 CAD. | 40, 9 |

And three of the ten context hints:

- Waterproof cycling jacket for people who ride to work in the rain
- Vented rainwear for commuters who overheat in a sealed coat
- Repairable outerwear for buyers who want to replace things less often

It also points out that the page links to Instagram. OpenAI does not allow that, so the ads could be refused until the link is gone.

| OpenAI's limits | Most | Aim for | About |
|-|-|-|-|
| **Title** | 50 characters | 16 to 24 | 3 to 5 words |
| **Description** | 100 characters | 32 to 48 | 6 to 9 words |
| **Context hints** | 2,000 for each ad group | no number given. We write 10 | OpenAI's own examples have 11 to 13 words |

Check a set of ads yourself:

```
python3 shared/chatgpt_text.py ads examples/b2c/draft_ads.csv --facts examples/b2c/page.txt --market CA
```

## Can you advertise?

| | United States | Canada |
|-|-|-|
| Shops, local services, travel, software, courses | Yes | Yes |
| Supplements, medical devices, cosmetic procedures | Yes, with review | No |
| Licensed lawyers | Yes, with review | No |
| Bank accounts, car loans, home or car insurance | Yes, with review | Only advertisers OpenAI has approved |
| Personal loans, financial planning, crypto | Only advertisers OpenAI has approved | No |
| Dating, alcohol, tobacco, gambling, cannabis, political ads | No | No |

A summary of OpenAI's [eligibility table](https://help.openai.com/en/articles/20001534-troubleshooting-onboarding-and-policy-issues-in-ads-manager) and [ad policy](https://openai.com/policies/ad-policies/) on 24 December 2026. The full list is in [chatgpt-ads-facts.md](shared/chatgpt-ads-facts.md). For other countries, some of these answers are wrong, so do not use this toolkit there.

## Dates to know

| When | Change |
|-|-|
| Now | [Creative enhancements](https://help.openai.com/en/articles/20001614-creative-enhancements-for-chatgpt-ads) are on by default for self-serve accounts. OpenAI may rewrite or translate your ads. Turn them off if the wording must stay as approved |
| Week of 4 January 2027 | [Max Bid and Max CPC retire](https://help.openai.com/en/articles/20001634-bidding-strategies-and-pricing-for-chatgpt-ads). Move to a target or to Intelligent bidding before then |

## OpenAI's rule or ours?

- **[OpenAI]** links to a page on OpenAI's own sites.
- **[House]** is a working rule, such as six ads and ten hints. Change it when your numbers say otherwise.

Where OpenAI's own pages disagree with each other, the facts file says so. ChatGPT Ads is in beta and changes often. If a decision depends on a fact and its date is more than 30 days old, open the link again.

## Works with the other toolkits

Campaign names use the same order as [google-ads-toolkit](https://github.com/mwinyitopping/google-ads-toolkit), [linkedin-ads-toolkit](https://github.com/mwinyitopping/linkedin-ads-toolkit) and [meta-ads-toolkit](https://github.com/mwinyitopping/meta-ads-toolkit), and [one ID for each idea](shared/campaign-id.md) follows it from the ad to your CRM.

[growth-marketing-toolkit](https://github.com/mwinyitopping/growth-marketing-toolkit) works across channels: it helps decide how much each one gets and whether it works.

## Limits

- Nobody can promise that OpenAI approves an ad. The scripts find common problems, not all of them.
- OpenAI publishes no benchmarks for these ads, so the toolkit gives none.
- OpenAI turns features on for some accounts first. If a setting is missing in yours, that may be why.
- This is advertising advice, not legal, medical, financial or privacy advice. In Quebec, ask a lawyer about language rules.
- Independent work, not made or endorsed by OpenAI. ChatGPT and OpenAI are trademarks of OpenAI.

## Contributing

Found a fact that is out of date? Open an issue with the link to OpenAI's page.

Shared files live in `shared/`. `skills/business-setup`, `shared/campaign-id.md` and the line about `about-business.md` in each skill are the same in every toolkit, so change them everywhere or not at all. After an edit, run:

```
./sync-shared.sh
python3 build-zips.py
python3 tests/test_toolkit.py
```

## Author and license

Made by [Mwinyi Topping](https://github.com/mwinyitopping). Free to use, change and share under the [MIT license](LICENSE).
