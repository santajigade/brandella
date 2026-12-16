---
title: "Facebook Your Algorithm: How Meta Ranks Interests People Choose"
slug: "facebook-your-algorithm-ranking-explained"
date: "2026-11-12T18:15:00+05:30"
updated: "2026-12-16T12:43:00+05:30"
author: "santajigade"
categories: ["social"]
primaryCategory: "social"
tags: ["Facebook", "Meta", "Your Algorithm", "Feed ranking", "Reels"]
description: "Meta explains how Facebook Your Algorithm turns typed interests into Feed and Reels ranking. What the new engineering post means for creators and brands."
focusKeyword: "facebook your algorithm"
takeaways:
  - "Facebook Your Algorithm, launched October 13, 2026, lets people type topics they want more or less of in Feed and Reels."
  - "An Engineering at Meta post on November 10, 2026 explained how chosen interests are retrieved, boosted, balanced and filtered."
  - "New interests get temporary extra weight and a daily cap per interest, after which normal engagement signals decide ranking."
  - "Topics marked Not interested in are filtered at several stages, including an LLM reranker and the on device cache."
  - "Requests for less AI generated or suggestive content use separate quality demotion signals, while named creators are filtered out directly."
image: "/images/covers/facebook-your-algorithm-ranking-explained.webp"
imageAlt: "Facebook Your Algorithm interest controls shaping Feed and Reels ranking"
format: "md"
---

Facebook Your Algorithm lets people type the topics they want more or less of, and Meta has now explained how those choices flow into Feed and Reels ranking. The explanation came in an Engineering at Meta post on November 10, 2026, about a month after the feature launched.

The post, [Your Algorithm: Giving People More Ways to Personalize Facebook Recommendations](https://engineering.fb.com/2026/11/10/ml-applications/your-algorithm-giving-people-more-ways-to-personalize-facebook-recommendations/), is written by eight Meta engineers. [Social Media Today](https://www.socialmediatoday.com/news/meta-publishes-explainer-on-your-algorithm-controls/874460/) highlighted it on November 11. For brands, publishers and creators, it is a rare look at how a stated preference blends with engagement signals, and at how fast a user can now remove your topic, or your page, from their feed. We have organised it around the questions marketers ask most.

![Facebook Your Algorithm: what happens when people add or remove interests](/images/infographics/ig-facebook-your-algorithm-ranking-explained-1.webp)

## What is Facebook Your Algorithm?

Meta introduced the tools on [October 13, 2026](https://about.fb.com/news/2026/10/introducing-your-algorithm-facebook/), calling them "a dedicated space to tell us exactly what you're into." People open it from the three dot menu on any post.

The engineering post describes three parts. A Lately summary gives a one sentence description of what the person has been watching recently. An Interested in list comes prefilled with interests Meta inferred from past activity. A Not interested in list holds topics the person marked as uninteresting, or content they hid or X'd out.

People can add interests in plain language, move them between lists or remove them, and changes apply to both Feed and Reels. Meta says the page and the ranking system read from the same preference store, so what people see on the page is what ranking actually uses.

## How does an added interest reach someone's feed?

Each interest a person adds drives four retrieval sources. Two find matching content directly, through search and clusters of related topics. Two extend reach through the content graph and similarity between items. Candidates that pass a relevance check against the interest then get a boost in late stage ranking.

This diagram from the same post shows where the preferences act in the ranking funnel.

<figure class="src-visual"><img src="/images/source/facebook-your-algorithm-ranking-explained-2.webp" alt="Meta diagram of where Your Algorithm preferences act in the Facebook ranking funnel"><figcaption>Image: <a href="https://engineering.fb.com/2026/11/10/ml-applications/your-algorithm-giving-people-more-ways-to-personalize-facebook-recommendations/" rel="nofollow noopener" target="_blank">Meta</a></figcaption></figure>

## Can one new interest take over the feed?

No, and Meta designed it that way. New interests get extra weight for a limited time so people notice the change. After that, ranking goes back to how people actually engage with that content. The system also spaces out recommendations for the same interest and caps each interest's daily contribution. In the post's words: "A new interest should show up, not take over."

Here is how each signal is handled, according to Meta.

| Signal | What Meta says happens |
| --- | --- |
| New interest added | Temporary extra weight, plus an extra fetch for fresh matching content |
| After the boost period | Normal engagement signals decide ranking |
| Many posts on one interest | Spaced out, with a daily cap per interest |
| Topic added to Not interested in | Filtered during ranking, by an LLM reranker and from the on device cache |
| Request to see less of a creator | That creator's content is filtered out directly |
| Request for less AI or suggestive content | Handled by separate quality demotion signals |

## What happens when someone picks Not interested in?

Removal is stricter than addition. Meta filters at several stages. An embedding comparison removes candidates too close to the listed topic, demotion rules push down near matches, and after ranking a fine tuned LLM reranker reviews the final list. On the device, cached content that matches the topic is dropped before it is shown.

Requests about quality, such as seeing less AI generated or sexually suggestive content, use dedicated demotion signals rather than topic matching. Social Media Today notes Meta's point that this can reduce AI generated content in feeds but will not eliminate it. When a person names a specific creator, that creator's content is filtered out directly.

## Where do large language models come in?

At four points. One LLM turns interest signals into readable topic names and writes the Lately summary. A smaller model checks that each phrase a person adds is a coherent topic, spots duplicates and maps it to a clean name. A fine tuned model reranks results to remove recently excluded topics. Another LLM acts as a judge that grades outputs during evaluation.

What the post does not include is just as useful to know: it shares no figures on adoption or on engagement impact.

## How should brands and creators adjust to Facebook Your Algorithm?

![What brands and creators should do now about Facebook Your Algorithm](/images/infographics/ig-facebook-your-algorithm-ranking-explained-2.webp)

Our reading of Meta's description, not official Meta advice, comes down to a few habits.

Make your topic obvious. Interests are matched by topic, so posts with a clear, consistent subject are easier to retrieve for people who chose that interest, and mixed, vague posts are harder to match.

Earn the second look. The boost for a new interest is temporary, and engagement decides after that, so content that gets saves, shares and comments keeps its place.

Do not give people a reason to opt out. Repetitive or low quality posting can lead people to add your topic or your page to Not interested in, and Meta filters those requests at several stages. In the same spirit, label AI content honestly rather than relying on unlabelled AI images to carry reach, since requests for less AI content feed quality demotion.

Watch reach by format. Changes apply to both Feed and Reels, so compare organic reach on each and review your [social media KPIs](/social-media-kpis-every-marketer-should-track/) monthly. The post covers organic recommendations only, so keep your [Meta Advantage Plus setup](/meta-advantage-plus-campaigns/) and paid creative testing on their own track.

The direction is clear. People get more direct control, and Meta is building ranking around what they say they want, not only what they click. That favours brands with a clear niche and loyal followers. If you are planning next year, our look at [Facebook marketing in 2026](/facebook-marketing-2026-whats-working/) covers the basics that still work, with one question to add: would someone who typed your topic into Your Algorithm be glad they saw your post?
