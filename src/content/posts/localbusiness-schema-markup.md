---
title: "Local Business Schema: Markup Guide With JSON-LD Examples"
slug: "localbusiness-schema-markup"
date: "2026-10-01T04:40:14"
updated: "2026-12-07T09:00:00+05:30"
author: "santajigade"
categories: ["local-seo"]
primaryCategory: "local-seo"
tags: ["LocalBusiness schema", "structured data", "local SEO", "JSON-LD"]
description: "Local business schema explained with copy ready JSON-LD, the properties Google requires, opening hours rules, multi location setup, WordPress and testing."
focusKeyword: "local business schema"
takeaways:
  - "Google requires only two properties for local business schema: name and a PostalAddress. Hours, geo, telephone, url and priceRange are recommended."
  - "Use the most specific schema.org subtype, such as Dentist, Restaurant or RealEstateAgent, instead of plain LocalBusiness."
  - "Review stars do not show when a business marks up reviews of itself, even through a Google or Facebook reviews widget."
  - "Each physical location needs its own page with its own LocalBusiness markup, linked to the brand with parentOrganization."
  - "Test in the Rich Results Test and the Schema Markup Validator, then check the live page with URL Inspection in Search Console."
image: "/wp-content/uploads/2026/10/LocalBusiness-schema-markup.webp"
imageAlt: "LocalBusiness schema markup"
words: 2842
views: 20
kind: "guide"
format: "md"
---

Local business schema is structured data, usually written in JSON-LD, that tells search engines the facts about a physical business: its name, address, phone number, opening hours and location on a map. Google needs only two properties, `name` and `address`. Everything else just makes the listing more complete.

Below you'll find the properties Google reads, code you can copy, setups for service area and multi location businesses, WordPress options, testing, and the mistakes that stop markup working. Every rule comes from [Google's LocalBusiness structured data documentation](https://developers.google.com/structured-data/local-businesses/) or schema.org, checked on 7 December 2026.

If structured data is new to you, read our plain guide to [what schema markup is](/what-is-schema-markup/) first, then come back here.

## What is local business schema?

Schema.org defines [LocalBusiness](https://schema.org/LocalBusiness) as "a particular physical business or branch of an organization." That one definition answers most "local business schema meaning" searches. The type is for places customers can visit or that serve a defined local area, not for online only brands.

LocalBusiness inherits from two parent types on schema.org: Organization and Place. That is why one block of markup can hold company details (telephone, email, brand, department) and place details (address, geo coordinates, opening hours, a map link) at the same time.

In short, a LocalBusiness is a Place and an Organization in one.

### Local business schema vs Organization schema

Organization schema describes a company as a whole. Local business schema describes a specific location where that company meets customers.

A chain of clinics would use Organization on its home page and LocalBusiness (or a subtype such as Dentist) on each clinic page. A single shop with one address can use LocalBusiness on the home page and contact page.

## Why local business schema matters for local SEO

Google says correct markup can help your business details show up in a knowledge panel when people search for your business on Search or Maps. It can also put businesses into carousels for searches about a business type, although the restaurant carousel is limited to a set of selected providers.

Through the same data you can share hours, departments and reviews with Google. Reservations and online orders run through a separate route, the Maps Booking API.

Be realistic about rankings, though. In Whitespark's 2026 Local Search Ranking Factors survey, which scores 187 factors, "Website Content Marked Up in Schema" sits at number 161 for the local pack and Maps, with a score of 49. A related factor, "NAP in Schema/JSON-LD on GBP Landing Page URL", ranks 118th with a score of 73.

Schema won't lift rankings on its own. What it does is make your facts easy for machines to read and match with your Google Business Profile. Proximity, reviews and profile quality still do most of the heavy lifting, as our guide on [how to rank higher on Google Maps](/how-to-rank-higher-on-google-maps-2026/) explains.

## Local business schema properties Google reads

Schema.org lists dozens of properties, but Google's own list is short. The image below shows the core rules, and the table after it covers every property worth adding.

![Table of local business schema properties Google requires and recommends, with rules for name, address, geo, hours, telephone and priceRange](/images/infographics/ig-localbusiness-schema-markup-1.webp)

| Property | Google status | Rule to follow |
|---|---|---|
| `name` | Required | The business name as customers know it |
| `address` (PostalAddress) | Required | Fill in as many address fields as you can |
| `geo.latitude`, `geo.longitude` | Recommended | At least 5 decimal places |
| `openingHoursSpecification` | Recommended | Times in hh:mm:ss, one object or an array |
| `telephone` | Recommended | Primary number with country and area code |
| `url` | Recommended | The fully qualified URL of this location, and it must work |
| `priceRange` | Recommended | Text such as "$$$", shorter than 100 characters |
| `menu`, `servesCuisine` | Recommended for food businesses | Full menu URL and type of cuisine |
| `department` | Recommended when you have one | A nested LocalBusiness for each department |
| `aggregateRating`, `review` | Only for review sites | Only when you collect reviews of other businesses |

Google also notes that LocalBusiness is a subtype of Organization, so Organization fields such as `logo`, `sameAs` and `email` are worth adding too.

Properties defined directly on LocalBusiness are `currenciesAccepted`, `openingHours`, `paymentAccepted`, `priceRange` and `floorLevel`. Others such as `areaServed`, `brand`, `hasMap` and `parentOrganization` come from the parent types.

### What is locality in schema?

Locality means the city or town. In the [schema.org PostalAddress type](https://www.schema.org/PostalAddress), `addressLocality` is the locality within the region, such as "Mountain View", while `addressRegion` is the state or province, such as "California".

The other address fields are `streetAddress`, `postalCode` and `addressCountry`. Schema.org recommends a two letter ISO 3166-1 code for the country, such as "US" or "IN".

### What does the brand property do?

The `brand` property comes from Organization. It names a brand the business sells or represents. A franchise outlet can use `brand` for the franchise name and `parentOrganization` for the company that owns the outlet. Schema.org notes that `parentOrganization` supersedes the older `branchOf` property.

## Choose the right subtype for your business

Google asks you to use the most specific LocalBusiness subtype you can, such as Restaurant, DaySpa or HealthClub. You can list more than one type as an array, but Google does not support `additionalType`.

| Business | Schema.org type to use |
|---|---|
| Dental clinic | `Dentist` |
| Restaurant or cafe | `Restaurant` (a FoodEstablishment) |
| Real estate office | `RealEstateAgent` |
| Law firm | `LegalService` |
| Hotel or guest house | `LodgingBusiness` |
| Car workshop | `AutomotiveBusiness` |
| Plumber, electrician, contractor | `HomeAndConstructionBusiness` |
| Shop | `Store` |
| Accounting or financial firm | `FinancialService` |
| Nothing fits | `LocalBusiness` |

Real estate is a common case: real estate schema markup for an agency or broker office is simply LocalBusiness with `"@type": "RealEstateAgent"`. Individual property listings are a separate topic.

## Local business schema markup example (JSON-LD)

Google says JSON-LD, Microdata and RDFa are all supported and that it recommends JSON-LD, according to its [general structured data guidelines](https://developers.google.com/search/docs/appearance/structured-data/sd-policies). JSON-LD sits in one script tag, so it does not touch your visible layout.

Here is a complete example for a made up dental clinic in Pune. Replace every value with your own real details.

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Dentist",
  "@id": "https://www.example.com/pune/#clinic",
  "name": "Sahyadri Dental Care",
  "image": [
    "https://www.example.com/images/clinic-front.jpg",
    "https://www.example.com/images/clinic-reception.jpg"
  ],
  "logo": "https://www.example.com/images/logo.png",
  "url": "https://www.example.com/pune/",
  "telephone": "+91-20-5555-0101",
  "email": "hello@example.com",
  "priceRange": "$$",
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "12 Example Road, Kothrud",
    "addressLocality": "Pune",
    "addressRegion": "Maharashtra",
    "postalCode": "411038",
    "addressCountry": "IN"
  },
  "geo": {
    "@type": "GeoCoordinates",
    "latitude": 18.50741,
    "longitude": 73.80769
  },
  "hasMap": "https://maps.google.com/?cid=YOUR_CID",
  "openingHoursSpecification": [
    {
      "@type": "OpeningHoursSpecification",
      "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"],
      "opens": "09:30:00",
      "closes": "19:00:00"
    },
    {
      "@type": "OpeningHoursSpecification",
      "dayOfWeek": "Saturday",
      "opens": "10:00:00",
      "closes": "14:00:00"
    }
  ],
  "sameAs": [
    "https://www.facebook.com/example",
    "https://www.instagram.com/example"
  ]
}
</script>
```

Notice what is missing: no `aggregateRating`. The reason is explained in the mistakes section below.

The `@id` gives this entity a stable identifier. Google's guidelines say you can use `@id` to link separate items on the same page, for example the clinic and the Organization that owns it.

### Opening hours examples for tricky schedules

Google's documentation gives exact patterns for hours that do not fit a normal week. Each snippet goes inside `openingHoursSpecification`.

Open 24 hours: set `opens` to "00:00" and `closes` to "23:59".

```json
{ "@type": "OpeningHoursSpecification",
  "dayOfWeek": ["Saturday", "Sunday"],
  "opens": "00:00", "closes": "23:59" }
```

Closed all day: set both `opens` and `closes` to "00:00".

```json
{ "@type": "OpeningHoursSpecification",
  "dayOfWeek": "Sunday",
  "opens": "00:00", "closes": "00:00" }
```

Open past midnight, such as 6 pm to 3 am: use a single object, with the closing time falling on the next day.

```json
{ "@type": "OpeningHoursSpecification",
  "dayOfWeek": "Saturday",
  "opens": "18:00:00", "closes": "03:00:00" }
```

Seasonal hours or a holiday closure: add `validFrom` and `validThrough` in YYYY-MM-DD format. Leave both out for hours that apply all year.

```json
{ "@type": "OpeningHoursSpecification",
  "opens": "00:00", "closes": "00:00",
  "validFrom": "2026-12-25", "validThrough": "2026-12-25" }
```

The older `openingHours` text property still exists on schema.org. It uses two letter day codes and 24 hour times, such as `"Mo-Fr 09:00-18:00"` or `"Tu,Th 16:00-20:00"`. It is fine for simple weekly hours, but `openingHoursSpecification` is the form Google documents for anything more detailed.

### Store with a department

Google shows a department store with a pharmacy inside it. The department is a nested LocalBusiness with its own hours and phone. Name it "{store name} {department name}", like "gMart Pharmacy", unless the department has its own brand, such as "Geek Squad".

```json
"department": [{
  "@type": "Pharmacy",
  "name": "gMart Pharmacy",
  "telephone": "+1-555-555-0102",
  "openingHoursSpecification": {
    "@type": "OpeningHoursSpecification",
    "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"],
    "opens": "09:00:00", "closes": "21:00:00"
  }
}]
```

For more schema templates (Organization, Article, BreadcrumbList and others) that sit next to LocalBusiness on a site, see our guide to [adding schema markup with JSON-LD](/how-to-add-schema-markup-json-ld/).

## How to add local business schema to your website

These steps work whether you hand code, use a CMS or use a plugin.

![Seven steps to add local business schema: pick a subtype, copy NAP from Google Business Profile, add geo and hours, add sameAs, place JSON-LD on the location page, test, then publish and recheck](/images/infographics/ig-localbusiness-schema-markup-2.webp)

1. Pick the type: choose the most specific subtype from the table above.
2. Copy your NAP: take the name, address and phone exactly as they appear on your Google Business Profile and on the page. Our [NAP consistency guide](/nap-consistency-hidden-local-seo-ranking-factor/) explains why they must match everywhere.
3. Get coordinates: find your pin in Google Maps and keep at least 5 decimal places.
4. Add the recommended fields: hours, telephone with country code, the location URL, images, logo, sameAs links and priceRange.
5. Place the script: put the JSON-LD on the page it describes. Google says structured data belongs on the page it is about, and it must match content visitors can see on that page.
6. Test: run the code or live URL through the Rich Results Test and the Schema Markup Validator.
7. Publish and monitor: inspect the live URL in Search Console and recheck after any theme change, redesign or plugin update.

### Which page should carry it?

For a single location business, the home page or contact page is the usual home for the markup, as long as the address and phone are visible there. For several locations, each location page carries its own block. Adding the same local markup to every page of a site, including blog posts, is a common error that AgencyAnalytics flags in its guide.

### Local business schema in WordPress

WordPress sites rarely need hand written code. The main plugins all output LocalBusiness JSON-LD:

- Rank Math: its knowledge base gives the path Rank Math SEO, then Titles and Meta, then Local SEO. There you pick a Business Type, address (two letter country code), hours, phone, price range and GeoCoordinates. Multiple locations is a PRO feature. Rank Math also notes the Attorney type is deprecated in favour of LegalService.
- Yoast: local business markup needs Yoast SEO Premium plus the Local SEO add on, according to Semrush's guide.
- Schema Pro: a dedicated schema plugin that both Semrush and BrightLocal list for WordPress.

Whichever plugin you use, view the page source afterwards and search for `application/ld+json`. Two plugins outputting two different LocalBusiness blocks for one page is a real risk.

### Local business schema tools and generators

| Tool | What it does | Best for |
|---|---|---|
| Rich Results Test (Google) | Shows which Google rich results the page can get and previews them | Checking Google eligibility |
| Schema Markup Validator (schema.org) | Validates any schema.org markup, without Google specific warnings | Catching general syntax and vocabulary errors |
| URL Inspection (Search Console) | Shows how Google sees the live, indexed page | Confirming Google read it after publishing |
| Structured Data Markup Helper (Google) | Builds markup by tagging parts of a page | First time generation |
| Merkle or Schema App generators | Form based JSON-LD builders | Quick drafts you then edit |
| Rank Math, Yoast Local, Schema Pro | Output markup from plugin settings | WordPress sites |

Google's testing page says to start with the Rich Results Test. The Schema Markup Validator replaced the old Structured Data Testing Tool and checks markup against schema.org in general.

AI chat tools can draft JSON-LD too, and Semrush shows that method. Treat any generated code as a draft: check every value against your real details and run it through both testers.

## Service area and multi location businesses

Two cases cause most confusion: businesses that travel to customers, and brands with many branches.

### Service area businesses

Google Business Profile calls a business that visits or delivers to customers, but does not serve them at its own address, a service area business. Plumbers and cleaners are the usual examples. Google's [service area help page](https://support.google.com/business/answer/9157481) says such businesses should remove the address from their profile and list only service areas, up to 20 of them. The whole area should not stretch beyond about 2 hours of driving from the base.

In schema, use `areaServed` with City, State or Country entries. BrightLocal's templates do exactly this for service area pages. Keep in mind that Google still lists `address` as required for its local business features, and its guidelines say items missing required properties are not eligible for rich results. So a page with only `areaServed` still helps machines understand your coverage, but it should not expect the same display as a storefront.

```json
"areaServed": [
  { "@type": "City", "name": "Pune" },
  { "@type": "City", "name": "Pimpri-Chinchwad" }
]
```

### Location page schema for chains and branches

| Your setup | What to mark up |
|---|---|
| One address, home page shows it | LocalBusiness (or subtype) on the home page |
| Several branches, one page per branch | Organization on the home page, LocalBusiness on each location page with `parentOrganization` pointing to the brand |
| All branches listed on one page | Organization with a `subOrganization` LocalBusiness entry for each branch |
| Online only brand, no address shown | Organization, not LocalBusiness |

This mapping follows AgencyAnalytics' multi location advice, and Semrush gives the same rule: one dedicated page per location, each with its own schema. BrightLocal adds that `hasMap` can link each location page to its matching Google Business Profile. Our [Google Business Profile guide for beginners](/google-my-business-profile-complete-guide-beginners/) covers setting up each listing properly before you mark it up.

## Common local business schema mistakes

- Marking up your own reviews: Google's [review snippet guidelines](https://developers.google.com/search/docs/advanced/structured-data/review-snippet) say that if the entity being reviewed controls the reviews about itself, its pages are ineligible for the star feature. That covers markup added directly and reviews pulled in through a Google or Facebook reviews widget. Put your effort into [getting more Google reviews](/how-to-get-more-google-reviews/) on your profile instead.
- Marking up hidden content: Google's guidelines say not to mark up content that is not visible to readers. If the schema lists hours or a phone number, show them on the page too.
- NAP that does not match: one phone number in schema, another on the profile and a third in a directory gives Google three conflicting answers.
- A plain text address: use the full PostalAddress object with separate street, locality, region, postal code and country fields.
- Coordinates with too few decimals: Google asks for at least 5 decimal places.
- A long priceRange: anything 100 characters or longer is not shown. Keep it short, like "$$" or "₹500 to ₹2,000".
- The wrong type: using plain LocalBusiness when Dentist or Restaurant exists, or using LocalBusiness for an online only brand.
- Fake or misleading details: Google warns that structured data issues can lead to a manual action, which removes rich result eligibility for the page. Check the Manual Actions report in Search Console if markup stops showing.
- Forgetting to retest: a theme or plugin update can remove or duplicate your script without warning.

## Local business schema checklist

Check these before and after you publish:

- Most specific subtype chosen
- `name` matches signage and Google Business Profile
- Full PostalAddress with `addressLocality`, `addressRegion`, `postalCode` and a two letter `addressCountry`
- `geo` with 5 or more decimal places
- `openingHoursSpecification` covers weekly hours, plus holiday closures with `validFrom` and `validThrough`
- `telephone` with country code, and a working location `url`
- `sameAs` links to your real social profiles
- No self-serving `aggregateRating` or `review`
- Every marked up fact is also visible on the page
- Only one LocalBusiness block per location page
- Rich Results Test shows no critical errors
- URL Inspection run on the live page, and the page is not blocked by robots.txt, noindex or a login

Google says crawling and indexing can take several days after you publish, so do not panic if nothing changes the next morning. Keeping your sitemap submitted and up to date helps Google find changed pages.

## FAQ about local business schema

### What is local business schema in simple words?

It is a short block of code, usually JSON-LD, that tells search engines your business name, address, phone, hours and map location in a format they can read without guessing. Schema.org defines LocalBusiness as a physical business or a branch of an organization.

### Which properties are required for local business schema?

Google requires only `name` and `address`. It recommends `geo`, `openingHoursSpecification`, `telephone`, `url` and `priceRange`, plus `menu` and `servesCuisine` for food businesses and `department` for stores with departments.

### Is local business schema a ranking factor?

Not a strong one. Whitespark's 2026 survey of 187 factors ranks "Website Content Marked Up in Schema" 161st for the local pack and Maps. Its value is making your business facts clear and consistent so Google can show them in knowledge panels and match your site to your Business Profile.

### Can I show star ratings for my own business with schema?

No. Google treats reviews of a business placed on that business's own site as self-serving, so they are not eligible for review stars, even when they come from an embedded Google or Facebook reviews widget.

### How do I add local business schema in WordPress?

Use a plugin such as Rank Math (Titles and Meta, then Local SEO), Yoast SEO Premium with the Local SEO add on, or Schema Pro. Fill in the business type, address, hours, phone and coordinates, then test the live page in the Rich Results Test.

### What is the best local business schema tool for testing?

Use Google's Rich Results Test to check eligibility for Google features, and the Schema Markup Validator for general schema.org errors. After publishing, check the live page with URL Inspection in Search Console.

### Do I need separate schema for each location?

Yes. Give every location its own page with its own LocalBusiness markup and real address, and link each one to the brand with `parentOrganization`. If all branches are on one page, list them as `subOrganization` entries under the Organization.
