---
title: "LinkedIn Advertising Targeting Options: Full 2026 List"
slug: "linkedin-ads-targeting"
date: "2026-10-08T11:51:09"
updated: "2026-12-07T09:00:00+05:30"
author: "santajigade"
categories: ["linkedin-ads"]
primaryCategory: "linkedin-ads"
tags: ["LinkedIn Ads", "ad targeting", "B2B advertising", "Matched Audiences"]
description: "LinkedIn advertising targeting options explained: company, job, contact and Matched Audiences, with limits, a B2B example and a setup checklist."
focusKeyword: "linkedin advertising targeting options"
takeaways:
  - "Location is the only required field. Add one company layer and one job layer, and keep to two or three facets when starting out."
  - "Job function plus seniority usually beats job titles alone, because titles vary and short title lists shrink audiences fast."
  - "Company lists take up to 300,000 companies and contact lists up to 300,000 records, but at least 300 members must match before ads serve."
  - "LinkedIn recommends over 50,000 members for Sponsored Content and over 15,000 for Message Ads."
  - "Lookalike Audiences ended in February 2024. Use Predictive Audiences, and turn off Audience Expansion for account based campaigns."
nextRead: "linkedin-marketing-strategy"
image: "/wp-content/uploads/2026/10/LinkedIn-Ads-targeting.webp"
imageAlt: "LinkedIn Ads targeting"
words: 2609
views: 16
kind: "guide"
format: "md"
---

LinkedIn advertising targeting options let you pick who sees your ad by where they work, what job they do, what they studied and how they have already interacted with your brand. Campaign Manager groups them into location, company, demographics, education, job experience, interests and traits, plus Matched Audiences built from your own data. The hard part is choosing two or three that fit your goal and still leave an audience big enough to spend your budget.

Below is every targeting option LinkedIn offers, with the limits that matter in practice, plus a worked B2B example, a CSV template for company lists, a seven step setup checklist and the mistakes that waste the most money. If LinkedIn ads are only one part of your plan, read our [LinkedIn marketing strategy for B2B companies](/linkedin-marketing-strategy/) alongside this.

## What LinkedIn ads targeting means

LinkedIn ads targeting is the set of filters in Campaign Manager that decides which members are eligible to see your ad. LinkedIn says its ads can reach 1 billion plus professionals in more than 200 countries and territories, so targeting is how you cut that down to the few thousand people who might actually buy from you.

LinkedIn differs from Meta or Google in two ways. Most of its data comes from what members put on their profile: job title, employer, skills, schools. And you can upload your own lists of companies and contacts and match them to real LinkedIn members.

On the [LinkedIn audience page](https://business.linkedin.com/advertise/ads/audience), LinkedIn also explains AND and OR logic. You can narrow or exclude audiences, for example targeting Software Engineer job titles with 5 or more years of experience while leaving out Design Engineers.

## LinkedIn advertising targeting options list

Here is the full list of targeting options for LinkedIn ads, based on LinkedIn's [ad targeting best practices page](https://business.linkedin.com/advertise/ads/targeting/ad-targeting-best-practices) and the targeting facets in LinkedIn's [Marketing API documentation on Microsoft Learn](https://learn.microsoft.com/en-us/linkedin/shared/references/v2/ads/targeting-facets).

| Group | Targeting options | Where the data comes from |
|---|---|---|
| Location | Country, state, city or metro area | Profile location or IP address. The only mandatory field |
| Company | Company name, industry, size, followers, connections | The member's current employer and its LinkedIn Page |
| Demographics | Age, gender | Inferred by LinkedIn |
| Education | Degrees, fields of study, member schools | Education listed on the profile |
| Job experience | Job title, job function, seniority, skills, years of experience | Profile, often partly inferred |
| Interests and traits | Member interests, LinkedIn Groups, member traits | Activity and content engagement on LinkedIn |
| Matched Audiences | Website retargeting, engagement retargeting, contact lists, company lists | Your own data and Insight Tag |
| Scaling tools | Predictive Audiences, Audience Expansion, LinkedIn Audience Network | LinkedIn AI and partner sites |

A few details from the API documentation help explain how these behave:

- Company size uses nine bands, from 1 employee up to 10,001 or more.
- Years of experience runs from 1 to 12, where 12 means 12 or more years.
- Age uses four brackets: 18 to 24, 25 to 34, 35 to 54 and 55 plus.
- Location can be based on profile location alone or on profile and IP location combined.
- LinkedIn notes that some values may be inferred rather than typed in by the member.

The API also explains the logic. A member qualifies when they match at least one value in each facet you fill in. In plain words, options inside one facet act as OR and widen the audience, and each new facet acts as AND and shrinks it.

## Company targeting options

Company targeting is usually the first layer for B2B campaigns. It answers one question: does this person work at the kind of company that buys from you?

### Company industry and company size

Industry targeting uses the industry on the employer's LinkedIn Page. Size uses the employee bands above. Together they make a quick firmographic filter, such as "software companies with 51 to 1,000 employees".

Start broad here. One industry and two or three size bands is plenty for a first campaign.

### Company name and company list targeting

You can type company names straight into Campaign Manager. ZenABM, an ABM software vendor, notes in its LinkedIn targeting options guide that this field takes up to 200 companies and that you should switch to a list upload above that.

For bigger account lists, LinkedIn's [company targeting page](https://business.linkedin.com/advertise/ads/targeting/company-targeting) says you can upload up to 300,000 company names as a CSV file. Matching can take up to 48 hours. You can also sync lists from audience partners such as HubSpot, Adobe, Marketo, Bombora and G2.

### Company followers and connections

You can target people who follow your Company Page or people connected to employees of a company. A Page with real followers gives this option more to work with, so it pays to [grow your LinkedIn Company Page](/grow-your-linkedin-company-page/) before you lean on it.

## Job targeting options: title, function, seniority and skills

Job experience filters decide which person inside the company sees the ad.

| Option | How it works | Use it when | Watch out for |
|---|---|---|---|
| Job title | Matches the current title on the profile | The role has a clear, common title | Titles vary a lot, so you miss people |
| Job function | Groups titles into categories such as Marketing or Sales | You want a whole department | Too broad alone, so pair with seniority |
| Seniority | Rank, from entry level up to owner and partner | You want decision makers | Adds little on its own |
| Skills | Skills listed on the profile | Technical roles with unclear titles | Often partly inferred |
| Years of experience | 1 to 12 plus years | Excluding juniors from a senior offer | Can overlap with seniority |

LinkedIn's own advice on the [best practices page](https://business.linkedin.com/advertise/ads/targeting/ad-targeting-best-practices) is to test these against each other. Duplicate a campaign and change only a few things, such as skills versus job titles, or industry versus job function.

Job function plus seniority is the safer default for most teams. ZenABM reports one test where a broad title like "marketing specialist" reached over 100,000 people, while three specific marketing leadership titles reached about 20,000. Short title lists shrink audiences fast.

## LinkedIn contact targeting and Matched Audiences

Matched Audiences let you use your own data. LinkedIn's [Matched Audiences tips](https://business.linkedin.com/advertise/ads/best-practices/matched-audiences-tips) list three kinds: retargeting, contact targeting and company targeting.

### Website and engagement retargeting

Install the LinkedIn Insight Tag on your site once, and you can retarget visitors to any page. A pricing page visitor can then see a different ad from someone who only read a blog post.

You can also retarget people who engaged with your Company Page, a LinkedIn event, a lead gen form, a single image ad, a document ad or a video ad. TripleDart, a B2B marketing agency, says in its targeting options guide that engagement retargeting lookback windows run from 30 to 365 days.

### Contact targeting

LinkedIn contact targeting matches a list of people to their LinkedIn accounts. Upload a CSV of email addresses or connect a CRM, then include or exclude those members. LinkedIn suggests excluding existing customers from prospecting campaigns and using contact lists to win back churned customers.

Search Engine Land's Matched Audiences guide gives the key limits:

- A matched audience needs at least 300 matched members to serve.
- LinkedIn recommends at least 10,000 email addresses for a contact list and at least 1,000 companies for a company list.
- Files can be up to 20 MB or 300,000 records.
- Lists are generally ready within 48 hours, sometimes longer.

Match rates are lower than many advertisers expect. ZenABM says contact lists reach about 60% at best, while company lists with website URLs can show reported match rates above 90%.

### Company list targeting: can you target specific companies on LinkedIn?

Yes. Upload a company list and LinkedIn matches it against company Pages. Then add job function and seniority so the ad reaches the buying team, not the whole company. Here is a simple CSV layout using the fields LinkedIn lists on its company targeting page:

```csv
companyname,companywebsite,industry,stocksymbol,companycountry
Northwind Analytics,northwind-analytics.example,Software Development,,India
Apex Flow Systems,apexflow.example,Industrial Automation,,Germany
Blue Harbor Logistics,blueharbor.example,Transportation and Logistics,BHL,United States
```

Always fill the website column. ZenABM found that adding company URLs and filling the template fields raised one list's match rate from about a third to 87%. It also advises uploading lists at least 48 hours before launch.

![LinkedIn ads targeting options compared by best use, from company lists to the Audience Network](/images/infographics/ig-linkedin-ads-targeting-1.webp)

## Interests, groups and member traits

Interest targeting groups members by the topics they engage with on LinkedIn. Groups targeting reaches members of specific LinkedIn Groups. Member traits add behaviour signals that LinkedIn infers from activity.

LinkedIn infers these options from activity rather than reading them from profiles. ZenABM suggests using interests only to trim audiences that are already very large, above about 150,000 members, and says even that works only about half the time. Treat them as a secondary layer, not your main filter.

If you run search campaigns too, this works much like the difference between targeting and signals in Google Ads, which we explain in [Google Ads audience signals explained](/google-ads-audience-signals-explained/).

## Predictive Audiences, Audience Expansion and the Audience Network

These three tools trade precision for reach, so switch each one on only when the campaign goal calls for it.

### What happened to Lookalike Audiences?

LinkedIn ended Lookalike Audiences on 29 February 2024. Search Engine Land reported that from March advertisers could not create or edit them, and unused ones were archived after a 30 day grace period. LinkedIn pointed advertisers to Predictive Audiences for contact list, conversion and lead gen form sources, and to Audience Expansion for other targeting.

### Predictive Audiences

Predictive Audiences, first launched in 2023, use AI to build a new audience that looks like a source you choose. Social Media Today reported in March 2025 that LinkedIn added company lists and retargeting sources as inputs. LinkedIn said early adopters using it for lead generation saw a 21% lower cost per lead.

### Audience Expansion

Audience Expansion finds members who are similar to your chosen audience. It helps awareness campaigns get scale. Turn it off for account based campaigns, or your ads will reach companies outside your list.

### LinkedIn Audience Network

The [LinkedIn Audience Network](https://business.linkedin.com/advertise/ads/linkedin-audience-network) shows your image, carousel and video ads on third party apps and sites, and it is on by default for those formats. You can exclude publisher categories based on IAB definitions, and reporting shows on network and off network results separately. Check that split before trusting the extra reach.

## How to target ads on LinkedIn: 7 step checklist

Build each campaign in this order so the audience stays relevant and large enough to deliver.

1. **Set the location.** It is the only required field. Choose the countries or regions you can actually sell to.
2. **Add one company layer.** Industry plus size, or an uploaded company list for ABM.
3. **Add one job layer.** Job function plus seniority, or a short list of titles if the role is clear.
4. **Add exclusions.** Current customers, your own employees, competitors and job seekers if they are not your buyers.
5. **Check the forecast.** LinkedIn recommends over 50,000 members for Sponsored Content and Text Ads, and over 15,000 for Message Ads. The hard minimum is 300.
6. **Decide on scale tools.** Audience Expansion and the Audience Network on for awareness, off for tight account lists.
7. **Launch and review.** After enough data, check the Demographics report in Campaign Manager and refine.

![How to target ads on LinkedIn in seven steps, from location to reviewing demographics](/images/infographics/ig-linkedin-ads-targeting-2.webp)

LinkedIn also offers ready made audience templates, such as IT Decision Makers, and free Audience Insights that show your audience's jobs, companies and interests. Both save setup time on your first campaign.

## Worked example: B2B targeting on LinkedIn

Say a fictional Pune software firm sells maintenance software to manufacturers in India and the Gulf. It wants demo requests from plant and operations leaders.

| Layer | Setting | Why |
|---|---|---|
| Location | India, United Arab Emirates, Saudi Arabia | Markets the sales team covers |
| Company | Industry: manufacturing sectors. Size: 201 to 5,000 employees | Big enough to need the software |
| Job | Function: Operations and Engineering. Seniority: Manager, Director, VP | Budget holders and users |
| Exclusions | Customer contact list, own employees | No wasted spend on existing buyers |
| Scale tools | Audience Expansion off, Audience Network on in a test copy | Keep fit tight, test extra reach |

If the forecast falls well below 50,000, the firm removes a size band or adds a related job function. Once the Insight Tag collects enough pricing page visitors, it adds a second campaign that retargets them with a demo offer. When lead gen forms produce a few hundred leads, it builds a Predictive Audience from them.

To turn those leads into pipeline, see our playbook on [how to generate high quality leads](/how-to-generate-high-quality-leads-2026/).

## Best alternatives to native LinkedIn targeting

Native targeting has gaps. ZenABM points out that LinkedIn cannot build audiences from your CRM events or third party intent signals on its own, and that there is no radius or geofence targeting.

Common ways to fill the gaps:

- CRM sync: connect HubSpot or Marketo so contact and company lists update automatically.
- Intent data partners: LinkedIn lists Bombora and G2 as audience partners for company targeting, so accounts showing buying intent can feed your campaigns.
- ABM platforms: tools such as ZenABM build audiences from account scores and CRM stages, then push them to LinkedIn.
- Other B2B channels: LinkedIn now also sells TV ads targeted by job role. See our report on [LinkedIn CTV ads in the UK](/linkedin-ctv-ads-uk-expansion/).

Start with native targeting and good lists, and add partners once list quality becomes what holds results back.

## Common LinkedIn ads targeting mistakes

- **Stacking too many filters.** LinkedIn advises no more than two or three targeting facets when starting out, because limited scale hurts early campaigns.
- **Relying on job titles alone.** Titles are typed freely, so the same role has dozens of names. Use function plus seniority.
- **Small or badly formatted lists.** Under 300 matched members, nothing serves. Fill the website column and aim for 1,000 or more companies.
- **Leaving Audience Expansion on for ABM.** It pushes ads outside your account list.
- **Ignoring the Audience Network report.** Check the on and off network split and exclude categories that do not fit your brand.
- **Not excluding customers.** Prospecting ads shown to current customers are wasted money.
- **Still planning around Lookalike Audiences.** They ended in February 2024. Use Predictive Audiences.

## FAQ about LinkedIn ads targeting

### What are the targeting options for LinkedIn ads?

LinkedIn ads can target by location, company (name, industry, size, followers, connections), demographics, education, job experience (title, function, seniority, skills, years of experience) and interests and traits. You can also use Matched Audiences built from website visitors, engagement, contact lists and company lists, plus Predictive Audiences and Audience Expansion.

### Can you target specific companies on LinkedIn?

Yes. Type up to about 200 company names into Campaign Manager, or upload a CSV of up to 300,000 companies as a Matched Audience. Matching can take up to 48 hours, and at least 300 members must match before the audience can serve.

### What is LinkedIn contact targeting?

Contact targeting matches a list of email addresses or other contact details to LinkedIn members. You upload a CSV or connect a CRM, then include those people in a campaign or exclude them. LinkedIn recommends at least 10,000 emails for good scale.

### What audience size is best for LinkedIn ads?

LinkedIn recommends more than 50,000 members for Sponsored Content and Text Ads and more than 15,000 for Message Ads. The absolute minimum for any audience is 300 members.

### How many targeting filters should I use on LinkedIn?

Start with two or three facets, such as one company filter and one job filter on top of location. Each extra facet narrows the audience, so add more only if the forecast stays large enough.

### Does LinkedIn still have Lookalike Audiences?

No. LinkedIn retired Lookalike Audiences on 29 February 2024. Predictive Audiences and Audience Expansion replaced them.
