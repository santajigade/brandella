---
title: "Business Profile Reviews API: Google's New v1alpha Explained"
slug: "business-profile-reviews-api-v1alpha"
date: "2026-12-19T06:46:00+05:30"
author: "santajigade"
categories: ["seo", "local-seo"]
primaryCategory: "local-seo"
tags: ["Google Business Profile", "reviews", "API", "local SEO"]
description: "Google's Business Profile Reviews API (v1alpha) adds a review summary and simpler paths. How it differs from v4.9 and whether to switch your review tools yet."
focusKeyword: "business profile reviews api"
takeaways:
  - "Google released the Business Profile Reviews API in v1alpha on December 8, 2026, as a standalone service separate from the v4.9 API."
  - "It has six methods, including a new review summary that returns the average rating and review count without listing reviews."
  - "Reply moderation status now comes back on get, list and search, so tools can check whether a reply was approved or rejected."
  - "Google says the v4.9 review methods remain available with no deprecation announced, and alpha features should not be used in production."
image: "/images/covers/business-profile-reviews-api-v1alpha.webp"
imageAlt: "Google Business Profile Reviews API v1alpha"
format: "md"
---

Google has split reviews out of its old Business Profile API. The new Business Profile Reviews API, released in v1alpha on December 8, 2026, lets developers "list, get, and search reviews, get the review summary" and manage replies, according to Google's [latest updates page](https://developers.google.com/my-business/content/latest-updates). It runs on its own host, businessprofilereviews.googleapis.com, instead of the shared mybusiness.googleapis.com endpoint.

Few marketers will call this API themselves. But almost every review dashboard, reputation tool and agency report that pulls Google reviews sits on top of it, so the change decides what those tools can show you next year.

## Six methods, one new

The [v1alpha guide](https://developers.google.com/my-business/content/reviews-api) lists six methods. Five replace methods that already exist in the Google My Business API v4.9, and one is new.

- `locations.reviews.list` returns a location's reviews, up to 50 per page, sorted by update time (the default) or by rating.
- `locations.reviews.get` returns a single review.
- `locations.searchReviews` returns reviews from several locations of one account in a single paginated response.
- `locations.getReviewSummary` is the new one. It returns the average rating and the review count without listing any reviews.
- `locations.reviews.updateReply` creates or replaces the owner's reply.
- `locations.reviews.deleteReply` removes it.

The [review summary reference](https://developers.google.com/my-business/reference/reviews/rest/v1alpha/locations/getReviewSummary) is short. You send an empty request to `locations/{location}/reviewSummary` and get back three fields: `name`, `averageRating` (1.0 to 5.0, one decimal place) and `reviewCount`. Google's example response shows an average of 4.6 from 128 reviews. Before this, a tool had to read the average and total from the list response.

## v4.9 against v1alpha, method by method

Google's [migration guide](https://developers.google.com/my-business/content/reviews-migration), last updated December 9, maps the old calls to the new ones.

| v4.9 (Google My Business API) | v1alpha (Business Profile Reviews API) |
|---|---|
| accounts.locations.reviews.list | locations.reviews.list |
| accounts.locations.reviews.get | locations.reviews.get |
| accounts.locations.batchGetReviews (POST with a body) | locations.searchReviews (GET with query parameters) |
| accounts.locations.reviews.updateReply (PUT) | locations.reviews.updateReply (PATCH, optional update mask) |
| accounts.locations.reviews.deleteReply | locations.reviews.deleteReply |
| No equivalent | locations.getReviewSummary |

The biggest change is in the resource names. The `accounts/{accountId}/` prefix is gone, so a review is now just `locations/{locationId}/reviews/{reviewId}`, and a reply is its own resource under that path. The OAuth scope stays the same: `business.manage`.

Several fields change too, and these are the ones that break code:

![Field changes in the Business Profile Reviews API v1alpha compared with v4.9: star rating, reviewer photo, anonymous flag, review count and reply state](/images/infographics/ig-business-profile-reviews-api-v1alpha-1.webp)

- `starRating` moves from an enum (ONE to FIVE) to a whole number from 1 to 5.
- `reviewer.profilePhotoUrl` is renamed `reviewer.profilePhotoUri`.
- `reviewer.isAnonymous` is not available in v1alpha.
- `totalReviewCount` becomes `totalSize`, and the average rating moves to the review summary.

### Reply status is easier to read

Replies to reviews go through moderation. In v4.9, Google's [review data guide](https://developers.google.com/my-business/content/review-data) says a single review fetched with get does not include the reply state or any policy violation, so tools had to use list or batch calls. In v1alpha, `reviewReply.reviewReplyState` (PENDING, APPROVED or REJECTED) and `reviewReply.policyViolation` come back on get, list and search alike. The reply call itself does not return the moderation result, so the guide tells developers to read the review again to check it.

### Unverified locations return nothing

Reviews and replies exist only for verified locations. For an unverified one, list returns an empty list, the summary returns zeros, get and updateReply return NOT_FOUND, and deleteReply returns FAILED_PRECONDITION. If a client's numbers suddenly read 0.0 stars and zero reviews, check verification before anything else. Our guide to the [Google Business Profile appeals form](/google-business-profile-appeals-form/) covers what to do when a profile is suspended.

## Should your review tools move to the Business Profile Reviews API now?

Not for production work. Google's [API versions page](https://developers.google.com/my-business/content/api-versions) says alpha versions have "no stability commitment and no defined lifespan", that alpha features "can change or be discontinued with at least 30 days' notice", and: "Don't use alpha features in production integrations." The migration guide says the v4.9 review methods "remain available, and no deprecation of these methods is announced at this time."

Quota is the other number to know. The [limits page](https://developers.google.com/my-business/content/limits) gives the Reviews API 300 queries per minute, which Google translates to about five requests per second. Google recommends exponential backoff with jitter when you hit a 429 error. Business Information calls have the same 300 query limit, but edits to a profile are capped at 10 per minute per profile, and Google says that cap cannot be increased.

<figure class="src-visual"><img src="/images/charts/chart-business-profile-reviews-api-v1alpha-1.webp" alt="Bar chart of Google Business Profile API limits: Reviews API 300 queries per minute, Business Information 300 queries per minute, Business Information edits 10 per minute per profile"><figcaption>Chart: Brandella Journal, data from <a href="https://developers.google.com/my-business/content/limits" rel="nofollow noopener" target="_blank">Google Business Profile APIs usage limits</a></figcaption></figure>

There is a small conflict in Google's own docs here. The migration guide says the Reviews API has a separate quota from v4.9, while the API versions page says v1 and v1alpha requests count against the same per-project quota. Test with your own project before you plan around either.

Our suggestion, depending on who you are:

If you build or maintain a review tool, start a test build against v1alpha now. Map the field changes above, switch star ratings to integers, and replace your average rating logic with the summary call. Keep v4.9 in production until Google moves the API out of alpha.

If you are an agency or a multi-location brand, ask your reputation vendor whether they plan to adopt the summary and reply status features. Faster reply status checks mean fewer replies stuck as "rejected" without anyone noticing. Our piece on [how to get more Google reviews](/how-to-get-more-google-reviews/) covers the reply side within Google's rules.

If you only use the Business Profile dashboard, nothing changes for you today. For the basics of the profile itself, see our [Google Business Profile guide for beginners](/google-my-business-profile-complete-guide-beginners/).

## FAQ about the Business Profile Reviews API

### Is v1alpha a sandbox where I can test safely?

No. Google says v1alpha "isn't a sandbox or test environment" and reads and writes the same live business data as v1. A test reply posted through v1alpha is a real public reply.

### Do I need new access to use it?

You need the Business Profile APIs set up with OAuth 2.0 and the Business Profile Reviews API enabled in your Google Cloud project. Google says projects already approved for the Business Profile APIs receive quota for it. A quota of 0 means access has not been granted yet.

### Will the v4.9 review methods stop working?

Not as of December 2026. Google says no deprecation of the v4.9 review methods is announced. For general availability versions, the API versions page promises that a deprecated major version stays available for at least 12 months after the announcement. It does not say how that applies to v4.9.
