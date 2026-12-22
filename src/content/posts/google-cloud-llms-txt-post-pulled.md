---
title: "Google Cloud llms.txt Post Pulled: What Search Says Instead"
slug: "google-cloud-llms-txt-post-pulled"
date: "2026-12-22T20:05:00+05:30"
author: "santajigade"
categories: ["seo", "technical-seo"]
primaryCategory: "technical-seo"
tags: ["llms.txt", "Google Cloud", "AI crawlers", "Markdown", "AI search"]
description: "Google pulled a Google Cloud llms.txt post that urged Markdown pages for AI crawlers and said fewer people click through. What Google Search actually advises."
focusKeyword: "google cloud llms.txt post"
takeaways:
  - "A Google Cloud blog post told sites to publish llms.txt and serve Markdown copies of pages to AI crawlers."
  - "Google removed it on December 20, 2026, saying it was framed too broadly and did not reflect Google Search guidance."
  - "Google Search's own AI guide says llms.txt and Markdown files will neither help nor harm visibility in Google Search."
  - "An Ahrefs study of 137,210 domains found 97% of llms.txt files got zero requests in May 2026."
image: "/images/covers/google-cloud-llms-txt-post-pulled.webp"
imageAlt: "Google Cloud llms.txt post pulled by Google"
format: "md"
---

Google has deleted a Google Cloud llms.txt post that told website owners to publish an llms.txt file and hand AI crawlers a Markdown copy of every page. It also said, in Google's own words, that "far fewer people click through to see the source" when AI tools answer a question.

The post went up around December 15, 2026 and was gone by December 20. A Google spokesperson told TechCrunch it "was framed too broadly and didn't reflect Google Search's guidance," and apologised for what it called an editorial lapse.

For SEO teams, the deletion settles a question that keeps coming up. Two Google teams gave two answers, and only one of them speaks for Google Search.

## What the Google Cloud llms.txt post told site owners

The post was titled "Is your website AI-crawler ready? How to optimize content so bots can read it." It was written by Vinod Muralidhar, Group Product Manager for Cloud CDN, and Mike Hansen, an Enterprise Customer Engineer, according to [Search Engine Roundtable](https://www.seroundtable.com/google-far-fewer-people-click-through-to-see-the-source-42804.html), which first reported it.

It opened with a blunt view of search traffic. The old deal, where a bot indexes your page and sends a human to click, was described like this: "That contract is breaking." AI systems "ingest page content directly, summarize it, and hand the user one answer," the authors wrote, and "Far fewer people click through to see the source." If a crawler cannot parse your page, they added, "There's no ranking penalty to notice. You're just absent."

The fix it pitched ran on Google Cloud. As [Search Engine Journal](https://www.searchenginejournal.com/google-cloud-markdown-llms-txt-ai-crawlers/602331/) summarised it, the post suggested:

- Serving a pre-rendered Markdown version of each page to AI crawlers, because many of them do not run JavaScript and generic parsers can miss tables, prices and specs.
- Publishing an llms.txt file, which the authors compared to a sitemap.xml. Every site could hand-craft one; sites with many pages, heavy JavaScript or visible AI crawler traffic should build the full setup.
- Spotting AI crawlers by User-Agent, by the published IP ranges of known LLM providers, or by an `Accept: text/markdown` header, which SEJ notes few crawlers send.
- Running it on Cloud Storage, Service Extensions, Cloud CDN and Cloud Load Balancing, with a Terraform module.

One example claimed a product page of about 150 KB as HTML shrank to about 2 KB as Markdown before compression. The post also said the Markdown had to match what humans see, and that Googlebot should keep getting normal HTML.

It even admitted the weak spot. SEJ reports the authors said there is no public evidence yet that a Markdown version changes how often AI answers cite a page.

### Why Google removed it

Search Engine Roundtable says Google took the page down, leaving only an archived copy. The statement to TechCrunch, quoted by SER, said the post "was framed too broadly and didn't reflect Google Search's guidance," that "Search drives significant traffic to millions of websites," and that "We removed the post to avoid confusion, and we're sorry for the editorial lapse."

[Startup Fortune](https://startupfortune.com/google-deletes-cloud-blog-post-on-ai-search-and-falling-clicks-blames-editorial-lapse/) adds that, according to TechCrunch, the Cloud Networking team wrote it for customers with specific AI agent crawling needs. Google has not said which parts clashed with Search guidance, or whether a corrected version will appear.

The click line is what made the post spread. [Business Today](https://www.businesstoday.in/technology/news/story/google-acknowledges-fewer-website-clicks-as-ai-answers-grow-then-deletes-blog-post-574875-2026-12-22) recalls that Google Search head Liz Reid said in a 2025 interview that organic clicks had stayed relatively stable year on year. Publishers watching traffic fall, the trend behind our report on [zero-click searches reaching about 65% in the US](/zero-click-searches-similarweb-2026/), read the Cloud wording very differently.

## Google Cloud's advice next to Google Search guidance

Google Search already answered the llms.txt question in its own [guide to optimizing for generative AI features](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide), last updated December 2, 2026. We covered that refresh in our story on the [Google AI optimization guide update](/google-ai-optimization-guide-update/), and the two documents disagree on almost every point.

| Question | Google Cloud post (removed) | Google Search guide |
|---|---|---|
| Publish llms.txt? | Yes, at least a hand-crafted one | "You don't need to create new machine readable files, AI text files, markup, or Markdown" |
| Effect on Google Search | Not the post's focus | Creating such files "will neither harm nor help" visibility or rankings |
| Markdown copies of pages | Serve them to AI crawlers | Not needed to appear in Google Search |
| Chunking content for AI | Not covered | "There's no requirement to break your content into tiny pieces" |
| What helps | Machine readable formats | Crawlable, indexed pages with a unique point of view and accurate, current information |

The Search guide also says AI Overviews and AI Mode "are rooted in our core Search ranking and quality systems," and that a page must be indexed and eligible to show with a snippet. That points back to ordinary crawling, which our guide to [Google's documented crawlers and fetchers](/google-crawlers-fetchers-documented/) explains. Search Engine Journal also recalls John Mueller calling Markdown conversion "such a stupid idea" in February 2026 and saying in May that it may suit developer docs, but "For non-developer sites, I don't think this makes much sense."

## Is anyone reading llms.txt files?

Very few people, going by the data. An [Ahrefs study](https://ahrefs.com/blog/llmstxt-study/) published in June 2026 checked 137,210 domains with traffic in May 2026. About 28% published an llms.txt file, and 97% of those files got zero requests that month.

The roughly 22,000 requests that did reach a file mostly came from tools, not AI products. The chart below redraws Ahrefs' breakdown of who asked for the files.

<figure class="src-visual"><img src="/images/charts/chart-google-cloud-llms-txt-post-pulled-1.webp" alt="Bar chart of who requested llms.txt files in May 2026, by bot category, from the Ahrefs study"><figcaption>Chart: Brandella Journal, data from <a href="https://ahrefs.com/blog/llmstxt-study/" rel="nofollow noopener" target="_blank">Ahrefs</a></figcaption></figure>

SEO audit tools made 21.7% of requests. AI agents made 10.5%, AI training crawlers 5.3%, AI assistants 2.5% and AI retrieval bots just 1.1%. Ahrefs says 77% of the bots reading llms.txt were not AI tools at all, and it calls the 19.5% AI share "the most generous possible reading." Ahrefs also notes its customers lean technical, so the 28% adoption figure is an upper bound.

## What to do with your site now

Do not rebuild your site for AI crawlers on the strength of a deleted post. For Google Search, the official line is unchanged: make pages crawlable, keep them indexed, and write content that offers something a summary cannot. An llms.txt file costs little, and Google says it will not hurt you, so keep one if it serves developers or another AI service you care about. Just do not count it as Google SEO work.

Check the basics the Cloud post got right. Load a key product or pricing page with JavaScript switched off and see whether prices, specs and tables are still in the HTML. If they only appear after scripts run, some crawlers will miss them, and server rendering fixes that for every bot at once.

If you do serve a different format to bots, keep it identical in substance to what people see. The Cloud authors made that point themselves, and it is what separates a text version from cloaking. For a wider view of the costs of crawler traffic, our piece on [AI bot traffic](/ai-bot-traffic-is-exploding/) is a good next read.

As for the click comment, measure your own exposure. Compare clicks, impressions and conversions from Search Console and analytics over the past year, page by page, before deciding how much AI answers are costing you.
