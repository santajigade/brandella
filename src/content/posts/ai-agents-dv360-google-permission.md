---
title: "AI Agents in DV360 Will Need Google's Permission in January"
slug: "ai-agents-dv360-google-permission"
date: "2026-12-24T06:44:00+05:30"
author: "santajigade"
categories: ["paid-media", "display-advertising"]
primaryCategory: "display-advertising"
tags: ["Display & Video 360", "AI agents", "Google Marketing Platform", "Search Ads 360", "Google Ads API"]
description: "AI agents in DV360 and other Google Marketing Platform tools will need Google's permission from January. What the email says and how to move to APIs."
focusKeyword: "ai agents in dv360"
takeaways:
  - "A Google email to DV360 customers says AI agents and agentic browsers may not scrape, access or change accounts in covered products unless Google permits it."
  - "The platforms program policies cover DV360, Search Ads 360, Campaign Manager 360, Google Ad Manager, Ad Manager 360 and Authorized Buyers."
  - "Google Ads Liaison Ginny Marvin said Google Ads has similar restrictions in its terms but no blanket ban on agents."
  - "Google points customers to its Marketing Platform APIs, Ad Manager APIs or other authorized integrations."
image: "/images/covers/ai-agents-dv360-google-permission.webp"
imageAlt: "AI agents in DV360 need Google permission"
format: "md"
---

Running AI agents in DV360 through the web interface is about to need Google's say-so. An email from the Display & Video 360 team, posted on X by Daypart CEO Jeromy Sonne on December 22, 2026 and [reported by Search Engine Journal](https://searchenginejournal.com/google-to-require-permission-for-ai-agents-in-display-video-360/602807) the next day, says Google will update its policies "in January" so that AI agents, agentic browsers and similar tools may not "programmatically scrape, access, collect, interact with, or modify" accounts, campaigns or ad data in covered products "unless permitted by Google."

The rule covers agents that only read data as well as ones that make changes. Teams that use a third-party AI agent, a cloud virtual machine or a custom script to work inside the DV360 web interface are told to move those processes out of it.

There is no exact date yet. The email gives no day in January, no enforcement start and no process for asking permission.

## Which Google tools are covered

The email ties the change to Google's [platforms program policies](https://support.google.com/platformspolicy/answer/3013851), which apply to six products. Google Ads is not one of them.

| Product | Covered by the platforms program policies? |
|---|---|
| Display & Video 360 | Yes |
| Search Ads 360 | Yes |
| Campaign Manager 360 | Yes |
| Google Ad Manager | Yes |
| Google Ad Manager 360 | Yes |
| Authorized Buyers | Yes |
| Google Ads | No, it has its own terms and Developer Policies |

When we checked the policy page, it had no wording about AI agents or agentic browsers yet. Its "prohibited activity" section already says you "must not engage in practices that circumvent or interfere with Google's advertising systems and processes." Its enforcement line is blunt: "we may suspend and/or terminate your account or particular ads."

Search Engine Journal also points to a related email to Ad Manager customers, posted on X on December 17, about the Ad Manager web interface. So DV360 is not the only Google platform team sending this kind of notice.

## Does this affect Google Ads?

Not directly, but agents in Google Ads still have rules. Some marketers took the DV360 email to mean AI agents would be blocked in Google Ads too, and Google Ads Liaison Ginny Marvin answered on December 23.

<figure class="src-visual"><blockquote class="twitter-tweet" data-dnt="true"><a href="https://twitter.com/adsliaison/status/2135733213532127522"></a></blockquote><script async src="https://platform.twitter.com/widgets.js"></script><figcaption>Google Ads Liaison Ginny Marvin on AI agents and Google Ads, December 23, 2026. Post: <a href="https://x.com/adsliaison/status/2135733213532127522" rel="nofollow noopener" target="_blank">Google Ads Liaison on X</a></figcaption></figure>

According to Search Engine Journal, she said Google Ads has "similar restrictions" in its terms and conditions, that there is "no blanket ban on agents," and that third-party integrations are fine if they follow Google's policies. Google's own route is different: the [Google Ads connected app in Gemini](/google-ads-connected-app-gemini/) can now pause campaigns and change daily budgets after you confirm.

Those policies already got stricter this year. On August 31, 2026, Google's ads developer team [renamed the Google Ads API Policy to Google Ads Developer Policies](https://developers.google.com/ads/blog/posts/2026/08/making-google-ads-more-secure-with) and moved integrations away from "programmatic proxies." The current [Google Ads Developer Policies](https://support.google.com/adspolicy/answer/6169371) name "the Google Ads API and other Google Ads developer tools like MCPs" and ban third-party hosted interfaces, wrappers, MCP servers or proxy endpoints that only re-expose Google Ads features.

The same page says it "doesn't restrict your own use of the Google Ads API in a programmatic or automated way," and allows open-source tools that users download and connect with their own credentials. End users of a third-party tool must sign in themselves to make changes to their accounts, and a tool may not replicate the Google Ads user interface.

Google says integrations should connect directly through "a dedicated Google Cloud project," and asked developers to keep their API Center contact email current because its compliance team contacts affected developers directly. A violation notice goes to the email on file with your Google Cloud project, sometimes with time to fix the problem without a penalty. Penalties there range from non-compliance fees to "termination of your Google Ads programmatic access." If you are new to the protocol behind many of these tools, our [MCP explainer for beginners](/mcp-model-context-protocol-explained-beginners/) covers the basics.

## Where the APIs fall short

Google's suggested route is to use "one or more of the Google Marketing Platform APIs, the Google Ad Manager APIs or another authorized integration," as quoted by Search Engine Journal. That works for some jobs and not others.

### Display & Video 360

DV360 campaigns can be managed through the DV360 API, which reached [v5 general availability](/dv360-api-v5-general-availability/) this month. Search Engine Journal notes that some line item types, including all YouTube and partners line item types, cannot be changed through the API, so teams that automate YouTube buying in DV360 have the biggest gap.

### Search Ads 360

The Search Ads 360 Reporting API is read-only. Changes have to go through bulk upload or automated rules, so an agent that edits SA360 campaigns has no direct API path to switch to.

### Campaign Manager 360

Campaign Manager 360 has its own API, so CM360 tasks that an agent now does in the browser can be checked against what that API supports.

## FAQ about AI agents in DV360

### When does the DV360 agent rule take effect?

The email says "January" and was sent in late December 2026, so the most likely reading is January 2027. Google has not given an exact day, and as of December 23 the platforms policy page had not changed.

### Can I still use my own scripts with the DV360 API?

The email targets agents, virtual machines and scripts that work in the web interface. It points customers to the Google Marketing Platform APIs and other authorized integrations, so API-based automation is the route Google is recommending.

### How do I get Google's permission for an agent?

Nobody knows yet. The email does not explain how to request permission, so ask your Google account team before January if an agent is part of your daily workflow.

### What happens if I keep using an agent in the interface?

The platforms program policies say Google may suspend or terminate accounts or ads that break them. Google has not said how it will detect agents or when enforcement starts.

Our advice: list every agent, browser extension and script that touches DV360, SA360, CM360 or Ad Manager through the browser, then map each one to an API or a bulk upload before the policy text goes live. For Google Ads work, check your tools against the Developer Policies and the [latest Google Ads API release](/google-ads-api-v26-3/), since the rules there are already in force.
