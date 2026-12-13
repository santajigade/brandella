---
title: "Claude Artifacts Desktop Apps: Mac, Windows and Linux"
slug: "claude-artifacts-desktop-apps"
date: "2026-11-26T17:42:00+05:30"
updated: "2026-12-13T22:53:00+05:30"
author: "santajigade"
categories: ["artificial-intelligence"]
primaryCategory: "artificial-intelligence"
tags: ["Claude", "Anthropic", "Claude artifacts", "AI tools", "Desktop apps"]
description: "Claude artifacts desktop apps are in beta: install an artifact as a Mac, Windows or Linux app with its own icon and window. Plans, access and limits compared."
focusKeyword: "claude artifacts desktop apps"
takeaways:
  - "Since November 24, 2026, Claude Desktop can install an artifact as an app with its own icon and window. The help center now lists Linux too."
  - "The beta is rolling out on Free, Pro, Max, Ultra, Team and Enterprise plans and needs desktop version 6.28899.0 or later on Mac and Windows, or 18.19841.1 or later on Linux."
  - "Apps start with browser-level access; you can grant app permissions or full access to the computer, and Claude asks again after every update."
  - "Building an app and its requests to Claude count toward plan usage limits, and the apps are not covered by zero data retention."
  - "It does not work on the web or mobile, or for Docs, Slides and Sheets template artifacts."
image: "/images/covers/claude-artifacts-desktop-apps.webp"
imageAlt: "Claude artifacts installed as desktop apps"
format: "md"
---

Anthropic has launched Claude artifacts desktop apps: you can now install an artifact as an app on your computer. In its [announcement on November 24, 2026](https://claude.com/resources/articles/install-as-app), Anthropic said an installed artifact "gets its own icon and opens in its own window instead of inside Claude." The [Claude help center article](https://support.claude.com/en/articles/18516354-install-an-artifact-as-an-app) says the feature is "rolling out in beta on Free, Pro, Max, Ultra, Team, and Enterprise plans."

For marketers, the small tools you already build in Claude, such as a UTM builder, a content calendar or a report viewer, can sit in your dock or Start menu like any other app. When you edit the artifact, the installed app picks up the change. [TestingCatalog](https://www.testingcatalog.com/anthropic-now-allows-installing-artifacts-as-desktop-apps/) quoted Anthropic engineer Felix Rieseberg saying he has used it to build "terminals, file managers, video editors, comms tools, and even little desktop pets."

The useful questions are comparisons: app versus artifact, one access level versus another, one plan or platform versus the next. This post takes them in that order.

## Claude artifacts desktop apps vs artifacts inside Claude

An installed app is the same artifact in a different container. Here is how the two differ, based on the help center.

| | Artifact in Claude | Installed app |
|---|---|---|
| Where it opens | Inside the Claude window | Its own window and icon |
| How you find it | Your Claude chats | "Claude Apps" folder in Applications on a Mac, or in the Start menu on Windows, plus File > Apps in Claude Desktop |
| Edits | Made in Claude | Picked up by the app, but Claude asks for permissions again |
| Sign in | Your Claude account | Same account, no API key or separate login, and you must be online and signed in to Claude Desktop |
| Access to your computer | Browser level | Browser level by default, more if you allow it |
| Keeps running after you close the window | Not applicable | Only menu bar and system tray apps |

To install one, open the artifact in the main Claude Desktop window, open its title menu or right-click it, select "Install as app", then select "Install". The option is also in the Share menu. On Windows you can add a desktop shortcut.

Uninstalling works through File > Apps: select the app and choose "Uninstall." That removes the permissions you granted but keeps the artifact.

## Three levels of access, side by side

This is the part IT teams will care about. Each app starts at the lowest level, and you choose whether to give it more.

- **Default:** only what it could do in a browser.
- **App permissions:** notifications, keyboard shortcuts, floating over other windows, and a menu bar item on macOS or a system tray icon on Windows.
- **Full access to this computer:** run programs and read, change or delete files "without asking each time".

An "Allow" covers one version of the app only. "After any update, including your own edits, Claude asks again." Full access is generally not allowed for apps with parts written outside your organization, or whose author Claude can't confirm. The help center also warns that "Anthropic doesn't review apps before you install them," and an app from outside your organization shows a warning. Full access isn't available in Claude for Teachers or to K-12 organizations.

## Plans and platforms compared

On Free, Pro, Max and Ultra you can install apps as the beta reaches your account. On Team plans the feature is on by default, but full computer access stays off until an admin enables it. On Enterprise plans the whole feature is off until an owner turns it on in Organization settings > Artifacts. Anthropic's announcement says HIPAA-ready organizations and hybrid deployments are excluded.

Platform support has widened since launch. Anthropic's announcement covered Mac and Windows, which need version 6.28899.0 or later. The help center now adds: "On Linux, you need version 18.19841.1 or later." It doesn't say where installed apps appear on Linux. "Apps aren't available on web or mobile."

On macOS, Claude can see an installed app through computer use but can't click or type in it.

Some limits apply everywhere:

- "Building an app, and any requests an app makes to Claude, count toward your plan's usage limits."
- "These apps aren't covered by zero data retention."
- Artifacts made from the Docs, Slides and Sheets templates, legacy artifacts and live artifacts from Claude Cowork can't be installed.

## Should your team install it?

These are our recommendations, not Anthropic guidance.

![Steps for Claude artifacts desktop apps: update Claude Desktop, pick one tool to install, keep default access, set admin rules, watch usage limits](/images/infographics/ig-claude-artifacts-desktop-apps-2.webp)

| Your situation | What we suggest |
|---|---|
| You use one Claude tool daily, like a campaign naming helper or brief template | Update Claude Desktop and install that one first. Our post on [Claude Sheets and Whiteboards](/claude-sheets-whiteboards-data-marketers/) has ideas for data tools worth building |
| The tool doesn't need files on your computer | Leave it at default access |
| Someone outside your company built the app | Never grant full access |
| You are a Team or Enterprise admin | Decide who may enable full access before staff start asking, and write it down |
| Your client contracts require zero data retention | Keep client data out of apps |
| The app calls Claude every few minutes | Watch usage, since it draws on the same plan limits as your chats. Our [Claude Fable 5.2 guide](/claude-fable-5-2-marketers/) covers Anthropic's latest model if you are choosing one for a heavy app |
| You need it on your phone or in a browser | Not possible yet |

Anthropic's [usage policy](/anthropic-usage-policy-ai-answer-seeding/) still applies to whatever you build. If you are comparing AI workspaces, [ChatGPT Space](/chatgpt-space-plus-users/) is OpenAI's take on shared pages and slides.
