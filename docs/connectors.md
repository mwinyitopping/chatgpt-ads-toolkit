# Connect to Ads Manager (optional)

You do not need this. Every skill works with a web page, a file or an export. Everything here was read on OpenAI's pages on 24 December 2026.

## In Claude

We found no OpenAI connector for Claude on OpenAI's ads pages. So copy the ads and hints into Ads Manager yourself, or use bulk upload:

1. In Ads Manager, choose **Create**, then **Upload bulk**, and download the **Standard** template for your account.
2. Attach that workbook to the chat and ask: "Put these ads and hints in this workbook. Do not change its tabs or headers."
3. Check every row, budget and status. Then upload it yourself.

If the ad group exists already, start from **Export for edit** instead, because an uploaded list of context hints replaces the old one. ([Bulk upload checklist](https://help.openai.com/en/articles/20001218-schema-checklist-for-bulk-campaign-uploads-in-ads-manager))

OpenAI also has an Advertiser API with keys. **Do not paste a key into a chat.** The API can create campaigns and change budgets. ([API](https://developers.openai.com/ads/api-overview))

Other companies sell connectors for ChatGPT Ads. Those are not OpenAI's, and you would be giving that company access to your account.

## In ChatGPT and Codex

OpenAI has its own **Ads Manager plugin**. It reads results, and it can create and edit campaigns, budgets included. OpenAI says it shows the exact change and asks before each one. Reviews never change the account. ([OpenAI's page](https://help.openai.com/en/articles/20001558-using-the-ads-manager-plugin-in-chatgpt-and-codex))

These skills and that plugin fit together: write and check the ads here, then ask the plugin to create them.

1. If you only need reports, use the **Viewer** role. It cannot change anything. ([Roles](https://help.openai.com/en/articles/20001273-managing-sign-in-and-account-access-for-ads-manager))
2. Read the whole confirmation each time: account, budget, dates, places and status. Ask for new ads to be created paused.
3. A person approves every budget change. Better still, make it yourself in Ads Manager.
4. The plugin does not receive conversion values, so it cannot report revenue. Bring that from your shop or CRM.
