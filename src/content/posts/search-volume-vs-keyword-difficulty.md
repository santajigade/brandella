---
title: "Search Volume vs Keyword Difficulty: How to Choose"
slug: "search-volume-vs-keyword-difficulty"
date: "2026-10-01T05:11:51"
updated: "2026-12-07T09:00:00+05:30"
author: "santajigade"
categories: ["keyword-research"]
primaryCategory: "keyword-research"
tags: ["search volume", "keyword difficulty", "keyword research"]
description: "Search volume vs keyword difficulty explained: what each metric means, what counts as good volume, the KD scale and how to pick between two keyword targets."
focusKeyword: "search volume vs keyword difficulty"
takeaways:
  - "Search volume estimates how often a keyword is searched each month; keyword difficulty estimates how hard it is to reach Google's top 10."
  - "Keyword Planner averages volume over 12 months and rounds it, and an Ahrefs study found it overestimated real impressions in 91.45% of cases."
  - "KD scales differ by tool. On Ahrefs, KD 40 means about 56 referring domains; on Semrush, 50 to 69 is labelled Difficult."
  - "There is no universal good search volume. A 10 to 100 search keyword can be worth it when the visitor is valuable to your business."
  - "Between high volume, high KD and low volume, low KD, most newer sites should take the low KD term first and build toward the harder one."
image: "/wp-content/uploads/2026/10/search-volume-vs-keyword-difficulty.webp"
imageAlt: "search volume vs keyword difficulty"
words: 3009
views: 19
kind: "guide"
format: "md"
---

Search volume vs keyword difficulty comes down to two different questions. Search volume estimates how many times people search for a keyword each month, so it measures demand. Keyword difficulty (KD) estimates how hard it would be to reach Google's top 10 for that keyword, so it measures competition.

You need both. A keyword with big volume and a KD your site cannot beat brings no traffic, and a keyword nobody searches brings none either. The useful targets sit where real demand, a difficulty you can realistically beat and the right search intent overlap.

This guide covers where each number comes from, what counts as a good search volume, how to read the KD scale in Ahrefs and Semrush, and a step by step way to choose between a high volume, high difficulty keyword and a low volume, low difficulty one.

## Search volume vs keyword difficulty at a glance

Most keyword tools show these columns side by side: keyword, intent, volume, trend, keyword difficulty, CPC (USD), competitive density and SERP features. Only two of them answer "is this worth writing for?", and they answer different halves of it.

| | Search volume | Keyword difficulty (KD) |
|---|---|---|
| What it estimates | Average monthly searches for the keyword | How hard it is to reach the top 10 organic results |
| Main data behind it | Google Ads data, often refined with each tool's own data | Links pointing at the pages that rank now (referring domains, authority) |
| Scale | A number or a range, such as 1K to 10K | 0 to 100 in most tools, but every tool calculates it differently |
| What it ignores | Clicks: a search is not a visit | Your own site's authority and the quality of the ranking content |
| Best use | Sizing demand and spotting seasonal swings | Filtering out keywords your site cannot win yet |

The two numbers come from different data, so one never explains the other. A keyword can have huge demand and be nearly impossible to rank for, or tiny demand and be wide open.

## What is search volume in SEO?

Ahrefs defines search volume as [the number of times, on average, that users enter a particular search query](https://ahrefs.com/blog/what-is-search-volume/) in a search engine each month. In Google Keyword Planner and many SEO tools it is an annual average, not this month's figure.

That detail matters more than most people realise. Ahrefs points out that a high number does not mean the keyword is popular right now: seasonal terms like "pumpkin spice" spike in August and fade by January, and dead trends like fidget spinners can still show high yearly averages.

Volume also counts searches, not people. One person searching the same phrase five times adds five to the total.

### Where search volume numbers come from

Most third party tools start from Google Ads data, the same source behind Keyword Planner, and then apply their own methods to refine it. That is why two tools rarely show the same number for the same keyword.

Google is open about the limits. Its [Keyword Planner forecasts help page](https://support.google.com/google-ads/answer/3022575?hl=en) says the number of searches is averaged over a 12 month period by default, that search volume statistics are rounded, and that searches are constantly fluctuating with seasonality, current events and other factors.

Keyword Planner also groups similar keywords into one bucket and shows them a shared volume. When Ahrefs compared 72,635 keywords in a [study of Keyword Planner against Search Console impressions](https://ahrefs.com/blog/gsc-gkp-search-volume-study/), it found:

- Keyword Planner overestimated "true" volume in 91.45% of cases.
- 54.28% of its figures were drastic overestimates, and 45.22% were roughly accurate (within 50% of Search Console impressions).
- Misspellings get merged: "ahrefs" showed 33,100 searches against 25,436 impressions because "ahref" is counted in.
- Distinct terms can be wrongly merged too: "chusky" (550K) was treated as a misspelling of "husky", although it is a separate dog breed.
- Local terms like "golf courses" showed a gap of 4x or more.

Treat any volume figure as a rough size, not a count. It is good for saying "this keyword is about ten times bigger than that one" and bad for forecasting exact traffic.

## How to determine search volume for keywords

You can check volume in four practical ways. Use at least two before you commit to a big piece of content.

1. **Google Keyword Planner.** Inside Google Ads, open Keyword Planner and choose "Get search volume and forecasts", then paste your keywords or upload a CSV. Without active ad spend you usually see ranges such as 1K to 10K rather than exact figures.
2. **An SEO tool.** Ahrefs, Semrush and similar tools show a single estimate plus difficulty, trend and CPC. Our [keyword research tools comparison](/best-keyword-research-tools-compared/) covers which ones suit small sites, and the [free SEO tools roundup](/10-best-free-seo-tools-every-marketer-should-use/) lists options that cost nothing.
3. **Google Search Console.** For keywords you already rank for, impressions are the closest thing to real data. Google's [definition of an impression](https://support.google.com/webmasters/answer/7042828?hl=en-GB) is that a user has seen, or potentially seen, a link to your site in Search, Discover or News. If you rank on page 1 for a query, its monthly impressions are a solid floor for true demand.
4. **Trend data.** Check whether the 12 month average hides a spike or a decline before you build a page around it.

If you check hundreds of keywords, pulling volumes by API saves hours. Our guide to [Python keyword research automation](/python-keyword-research-automation/) shows how.

### Reading a keyword spreadsheet

Keyword exports and briefs often look like this: keyword, target page, volume a month, volume basis, difficulty (0 to 100), CPC (USD), tier and notes. Here is a filled example for a fictional plumbing business in New Jersey, using made up numbers to show how the columns work together.

| Keyword | Volume/mo | KD | CPC (USD) | Intent | Decision |
|---|---|---|---|---|---|
| plumber | 90,000 | 88 | 25.00 | Mixed | Skip for now |
| emergency plumber near me | 9,000 | 41 | 38.00 | Transactional | Service page, priority 1 |
| water heater repair cost | 1,200 | 18 | 9.00 | Commercial | Guide, priority 2 |
| how to fix a running toilet | 6,000 | 52 | 1.50 | Informational | Later, low business value |
| tankless water heater install nj | 90 | 6 | 22.00 | Transactional | Quick win, priority 3 |

The highest volume row is the worst pick for a small site, and the 90 search row may bring more paying customers than the 6,000 search one. That is the whole point of reading volume and difficulty together.

## What is a good search volume for a keyword?

There is no single good number. Ahrefs' answer is that it depends: it suggests going after keywords with only [10 to 100 searches](https://ahrefs.com/blog/what-is-search-volume/) if they have high value for your business, and ignoring 10K+ keywords that do not fit your business or are very hard to rank for.

Use these rough rules instead of a fixed threshold:

- **Business value beats size.** A buyer keyword with 50 searches can be worth more than an informational one with 5,000.
- **Your niche sets the scale.** In B2B and industrial niches, a few hundred searches a month can be a big keyword. In consumer topics, it is small.
- **Volume is not clicks.** Ahrefs reports that of 5.1 trillion searches in 2020, an estimated 33.59% led to clicks on organic results. Ads and featured snippets take some of the rest, and even the top result shares the clicks with every other result.
- **Look at the whole topic.** Ahrefs suggests traffic potential, the organic traffic the number 1 page gets from all the keywords it ranks for, as a better guide than the volume of one phrase. A page often ranks for hundreds of variants.

### Low and no search volume keywords

"No search volume" or "0 to 10" in a tool does not prove nobody searches it. As the Ahrefs study above shows, the figures are rounded and grouped estimates, and long, specific phrases often fall below what tools can measure.

Still, a zero or near zero keyword is only worth its own page when the few visitors it brings are valuable: a buyer query, a niche B2B question, or a new trend that tools have not caught up with. Otherwise, cover it as a section inside a broader page that targets the main term.

You cannot increase the search volume of a keyword by yourself. What you can grow is the number of keywords one page ranks for, by covering the topic fully, and your own branded searches over time.

## What is keyword difficulty?

Keyword difficulty is a 0 to 100 score that estimates the effort needed to rank in Google's top 10 for a keyword. Higher means harder. Google does not publish anything like it; every SEO tool builds its own version from its own link index.

### How Ahrefs calculates KD

Ahrefs keeps it simple. It counts the referring domains (unique websites linking in) of the top 10 ranking pages, and the more they have, the higher the KD. The [Ahrefs keyword difficulty checker](https://www.ahrefs.com/keyword-difficulty) says the scale is not linear and publishes how many referring domains each score roughly needs to reach page 1:

| Ahrefs KD | 0 | 10 | 20 | 30 | 40 | 50 | 60 | 70 | 80 | 90 |
|---|---|---|---|---|---|---|---|---|---|---|
| Referring domains needed | 0 | 10 | 22 | 36 | 56 | 84 | 129 | 202 | 353 | 756 |

The steps get steep near the top: going from KD 80 to 90 takes more than twice the links. Ahrefs also notes that KD ignores on-page factors and measures the chance of reaching the top 10, not the top 3 or number 1.

### How Semrush calculates KD%

Semrush uses more inputs. Its [knowledge base](https://www.semrush.com/kb/1158-what-is-kd) says KD% is based on the median number of referring domains pointing to the ranking URLs, the median ratio of dofollow to nofollow links, the median Authority Score of the ranking domains, and the SERP features of the keyword itself.

Semrush also gives each band a plain meaning, which makes it the most useful keyword difficulty scale for beginners:

| Semrush KD% | Label | What Semrush says it takes |
|---|---|---|
| 0 to 14 | Very easy | Best chance for new pages to rank quickly with the least effort |
| 15 to 29 | Easy | Quality content that matches intent; achievable for a new domain |
| 30 to 49 | Possible | Well structured content, properly optimized for the keyword |
| 50 to 69 | Difficult | Some quality backlinks plus optimized, well structured content |
| 70 to 84 | Hard | Substantially better backlinks and unique, well optimized content |
| 85 to 100 | Very hard | Major effort in content, link building, on-page SEO and promotion |

![Semrush keyword difficulty scale showing six KD bands from very easy to very hard and what each takes to rank](/images/infographics/ig-search-volume-vs-keyword-difficulty-1.webp)

### Why the same keyword gets different scores

Ahrefs builds KD from links only, while Semrush mixes links with authority and SERP features. Different inputs and different link indexes give different numbers on the same 0 to 100 scale, so a keyword can score 35 in one tool and 52 in another without either being wrong.

The fix is simple: never compare a KD from one tool with a KD from another. Pick one tool and judge every keyword on its scale.

KD also describes an average site, not yours. A site with strong authority in a topic can rank for higher KD terms than a new blog, so your personal difficulty may be lower or higher than the score shows.

## High volume, high difficulty or low volume, low difficulty?

This is the decision the two numbers exist for. When you have one keyword with high volume and high KD and another with low volume and low KD, work through these six steps.

![Six step method to choose between a high volume high difficulty keyword and a low volume low difficulty keyword](/images/infographics/ig-search-volume-vs-keyword-difficulty-2.webp)

1. **Check intent first.** Search both keywords and look at what ranks. If the results are product pages and you planned a blog post, the keyword is not yours, whatever the numbers say. Our guide to [search intent](/what-is-search-intent-practical-guide/) explains how to read it.
2. **Find your realistic KD ceiling.** Look at the KD of keywords you already rank on page 1 for. That is roughly what your site can win today.
3. **Count the links you would need.** Compare the referring domains the top 10 have (on Ahrefs, KD 70 means about 202) with what you can honestly earn in the next six months.
4. **Look past the raw volume.** Check how much traffic the top page really gets and how many clicks are left after ads and featured snippets.
5. **Score business value.** Ask whether this visitor will buy, sign up or come back.
6. **Sequence, do not just choose.** Take the low KD keyword now and plan the hard one as a later pillar page that the smaller pages link to.

### A worked example

Say a new marketing blog compares two targets. Keyword A has 12,000 searches and KD 72. Keyword B has 700 searches and KD 19.

On the Ahrefs scale, KD 72 needs over 200 referring domains to reach page 1, which a new blog will not have this year. KD 19 sits in Semrush's "easy" band, which needs good content that matches intent. Ranking third for keyword B brings real visits within months, while keyword A would sit on page 5 and bring almost nothing.

So the answer for most newer sites is keyword B now, plus a plan for keyword A. Write several related low KD pages, link them together in a [topic cluster](/how-to-build-topic-clusters-that-rank/), and come back to the hard keyword once those pages have earned links and rankings.

The high volume keyword wins when your site already ranks for similar KD terms, when you can earn the links it needs, or when its business value is high enough to justify months of work.

## A simple keyword prioritisation score

If you want one number to sort a list, use a basic opportunity score and then override it by hand:

```text
Opportunity = (Volume x Business value) / (KD + 10)

Business value: 1 = informational, 2 = commercial, 3 = transactional
Adding 10 to KD stops very low KD keywords from dominating the list.
```

With the plumbing example above, "tankless water heater install nj" scores (90 x 3) / 16 = 16.9, while "plumber" scores (90,000 x 2) / 98 = 1,836. The formula still favours the head term, which is why the last step is always manual: drop anything above your KD ceiling, then sort what is left. After that filter, "emergency plumber near me" scores (9,000 x 3) / 51 = 529 and goes to the top.

## Keyword prioritisation checklist

Run through this list before you add a keyword to your content plan:

- [ ] The top results match the page type you plan to write.
- [ ] KD is at or below the KD of keywords you already rank for, in the same tool.
- [ ] You checked volume in at least two places, or in Search Console impressions.
- [ ] You looked at the 12 month trend, not only the average.
- [ ] The visitor has clear business value for you.
- [ ] No other page on your site already targets this keyword.
- [ ] You know which existing pages will link to the new one.
- [ ] Variants and long tail phrases are covered as sections, not separate pages.

## Common mistakes with search volume and keyword difficulty

Most prioritisation mistakes come from treating one of the two numbers as the whole answer.

- **Chasing the biggest volume on the screen.** Filter by a KD your site can beat first, then sort by volume.
- **Comparing KD across tools.** A 40 in Ahrefs and a 40 in Semrush are not the same thing.
- **Treating volume as traffic.** Searches are not clicks, and the number 1 result shares clicks with ads, featured snippets and the other results.
- **Trusting an annual average for a seasonal keyword.** Check the trend before you plan publish dates.
- **Ignoring low volume buyer keywords.** A cluster of small, specific terms often adds up to more traffic and more sales than one head term.
- **Skipping the SERP check.** KD is an average built from links; it cannot tell you that the top results are outdated or off intent.
- **Writing new pages instead of improving old ones.** Crawl your site with a tool like [Screaming Frog](/screaming-frog-seo-spider-beginners-guide/) and check Search Console to find pages that already rank on page 2 or 3 for good keywords.

## FAQ about search volume and keyword difficulty

### What is the difference between search volume and keyword difficulty?

Search volume estimates how many times a keyword is searched each month, so it measures demand. Keyword difficulty estimates how hard it is to reach Google's top 10 for it, so it measures competition. Look at both together, along with search intent.

### What is a good search volume for a keyword?

It depends on your niche and the value of each visitor. Ahrefs suggests that keywords with only 10 to 100 searches a month are worth targeting when they have high business value, and that 10K+ keywords are not worth it if they do not fit your business or are very hard to rank for.

### What does search volume mean?

Search volume is the average number of times a query is entered in a search engine each month. In Keyword Planner it is averaged over 12 months and rounded, so it is an estimate, not a live count.

### What is a good keyword difficulty score?

On Semrush, 0 to 14 is very easy and 15 to 29 is easy, which suits new sites. 30 to 49 is possible with well optimized content, and 50+ usually needs backlinks. The best score for you is one at or below the KD of keywords you already rank for.

### Why do some keywords show no search volume?

Tools round and group their estimates, and long, specific phrases often fall below what they can measure. An Ahrefs study found Keyword Planner overestimated volume in 91.45% of cases, so the numbers are rough in both directions. Search Console impressions are the best check for keywords you already rank for.

### Should I target a high volume, high difficulty keyword or a low volume, low difficulty one?

For most newer or smaller sites, start with the low difficulty keyword if its intent and business value are right. Use those pages to earn links and rankings, then target the harder keyword with a pillar page once your site can compete for it.
