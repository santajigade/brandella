---
title: "Python and Pandas for SEO Reporting: Search Console to Excel"
slug: "python-and-pandas-seo-reporting"
date: "2026-08-25T07:46:37"
updated: "2027-01-01T18:30:00+05:30"
author: "santajigade"
categories: ["development", "python"]
primaryCategory: "development"
description: "Use Python and pandas for SEO reporting: pull Search Console data day by day, clean and pivot it, add branded and AI data, export to Excel and schedule it."
focusKeyword: "Python and Pandas"
takeaways:
  - "Query the Search Console API one day at a time and page with startRow in steps of 25,000 until a request returns 0 rows."
  - "Pull totals with only the date dimension; grouping by page or query can drop some data."
  - "After grouping, recompute CTR from summed clicks and impressions instead of averaging the ctr column."
  - "brandedClassification, webMultimodal and the generativeAi scope, added in November and December 2026, make branded, Lens and AI feature reports possible."
  - "Write each table to its own Excel sheet or CSV and schedule the run a few days into the month, after the 2 to 3 day data delay."
image: "/wp-content/uploads/2026/08/Python-and-Pandas.webp"
imageAlt: "Python and Pandas"
words: 2167
views: 42
kind: "guide"
format: "md"
---

Python and pandas turn a weekly copy and paste job into a script: pull Search Console data through the API, clean and pivot it in a DataFrame, and write the same Excel or CSV report every time without a mistyped cell. This guide walks through it like a notebook, one cell at a time, with the output each step produces.

The reason to bother is simple arithmetic. An agency with 10 clients that spends 2 hours on each monthly report spends 20 hours a month, about 2.5 working days, copying numbers. A script does that part. The person who used to paste numbers spends the time reading them and deciding what they mean for the client.

The pipeline has seven steps. It pulls data one day at a time with `startRow` paging, stays inside the API quotas, cleans and pivots the rows in pandas, runs on a small sample dataset, adds GA4 landing page data, exports the result, and runs on a schedule. It also covers the additions Google made to the API in November and December 2026.

## What the Search Console API returns

Everything starts with one endpoint. The [Search Analytics query method](https://developers.google.com/webmaster-tools/v1/searchanalytics/query) is a POST to `https://www.googleapis.com/webmasters/v3/sites/{siteUrl}/searchAnalytics/query`, and a read only report needs only the `webmasters.readonly` scope. Each response row has `keys` (one value per dimension you asked for), `clicks`, `impressions`, `ctr` and `position`.

These are the request fields a reporting script uses:

| Field | Values | What to know |
|---|---|---|
| `startDate`, `endDate` | `YYYY-MM-DD` | Pacific time, and both dates are included |
| `dimensions` | `country`, `device`, `page`, `query`, `searchAppearance`, `date`, `hour`, `brandedClassification` | One key per dimension in each row |
| `type` | `web` (default), `image`, `video`, `news`, `discover`, `googleNews`, `webMultimodal` | One search type per request |
| `dimensionFilterGroups` | Filters on dimensions | For example, one folder or one country |
| `aggregationType` | `auto`, `byPage`, `byProperty` | How results are grouped |
| `rowLimit` | 1 to 25,000 (default 1,000) | Set it to 25,000 for reporting |
| `startRow` | Zero based number | Used for paging |
| `dataState` | `final` (default), `all`, `hourly_all` | Which data to include |

Two details in that reference catch people out. `ctr` comes back as a number from 0 to 1, not a percentage. And Google states that the API does not guarantee to return all rows, so treat query level exports as a large sample of your data rather than a complete list.

### What changed in November and December 2026

On [November 16, 2026](https://developers.google.com/search/blog/2026/11/search-analytics-api-update), Google added three things to the Search Analytics API:

- `brandedClassification`, which groups or filters queries as `BRANDED` or `NON_BRANDED`.
- `type=webMultimodal`, which covers searches from Google Lens, Circle to Search and image uploads.
- `filterLists`, which lets one request filter for several countries or devices at once.

On [December 9, 2026](https://developers.google.com/search/blog/2026/12/search-console-api-ai-platforms?hl=en), a `generativeAi` scope followed. It returns clicks, impressions and CTR for AI features (AI Overviews, AI Mode and Discover generative AI), with data from May 18, 2026. There is no average position and no query breakdown. We covered both announcements as news: [branded queries and Lens data in the API](/search-analytics-api-branded-queries/) and [generative AI data in the Search Console API](/search-console-api-generative-ai-data/).

## Step 1: set up Python and credentials

Five packages cover the pipeline. Create an isolated environment so package versions don't clash:

```bash
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate

pip install pandas google-api-python-client google-analytics-data openpyxl matplotlib
```

[pandas](https://pandas.pydata.org/docs/) does the cleaning, merging and math. `google-api-python-client` talks to Search Console, and `google-analytics-data` is Google's official client for the GA4 Data API. `openpyxl` writes the Excel file, and `matplotlib` draws the trend chart.

Authentication uses a service account. Give the service account's email address access to the Search Console property, then load its key file:

```python
from google.oauth2 import service_account
from googleapiclient.discovery import build

SCOPES = ['https://www.googleapis.com/auth/webmasters.readonly']
creds = service_account.Credentials.from_service_account_file(
    'service_account.json', scopes=SCOPES
)
service = build('searchconsole', 'v1', credentials=creds)
```

Keep `service_account.json` out of version control. Step 7 moves it into a secret.

## Step 2: pull one day at a time with startRow paging

The first version of this guide sent one request for a whole month with `rowLimit` set to 5,000. That returns the top 5,000 rows and silently drops the rest. Google's guide to [getting all your data](https://developers.google.com/webmaster-tools/v1/how-tos/all-your-data) recommends a different pattern: query one day at a time, and page through each day by raising `startRow` by 25,000 until a request comes back with 0 rows. You can get at most 50K rows per day per search type.

```python
import time
import pandas as pd
from googleapiclient.errors import HttpError

def fetch_day(site_url, day, dimensions, search_type='web'):
    """All rows for one day, paged by startRow in steps of 25,000."""
    rows, start = [], 0
    while True:
        body = {
            'startDate': day,
            'endDate': day,
            'dimensions': dimensions,
            'type': search_type,
            'rowLimit': 25000,
            'startRow': start,
        }
        try:
            resp = service.searchanalytics().query(
                siteUrl=site_url, body=body
            ).execute()
        except HttpError as err:
            print(f'{site_url} {day}: {err}. Waiting 15 minutes.')
            time.sleep(15 * 60)
            continue
        batch = resp.get('rows', [])
        if not batch:
            break
        rows.extend(batch)
        start += 25000
    return rows

def fetch_range(site_url, start_date, end_date, dimensions, search_type='web'):
    frames = []
    for day in pd.date_range(start_date, end_date).strftime('%Y-%m-%d'):
        day_rows = fetch_day(site_url, day, dimensions, search_type)
        if day_rows:
            df = pd.DataFrame(day_rows)
            df['date'] = day
            frames.append(df)
    return pd.concat(frames, ignore_index=True) if frames else pd.DataFrame()
```

### Stay inside the quotas

The [usage limits page](https://developers.google.com/webmaster-tools/limits) sets Search Analytics quotas at 1,200 queries per minute per site and per user, and 40,000 queries per minute and 30,000,000 queries per day per project. There is also a load quota, and if you exceed it you should wait 15 minutes. That is why the retry above sleeps for 15 minutes. It retries on any API error for simplicity, so in production log the error and stop after a few attempts.

A month of daily requests for one site is a few dozen calls, far below those numbers. The quotas matter when you loop over many clients and many dimension combinations in one run.

### Totals and dimensions

Grouping by `page` or `query` can drop some data. For accurate totals, Google's advice is to leave `page` and `query` out of the request. So the script makes two pulls: one with only `date` for the trend line and headline totals, and one with `query` (or `page`) for the detailed tables. Never sum the query table and call it your total.

Data typically becomes available after 2 to 3 days, so end every date range at least 3 days before the day the script runs.

![Six step flow for pulling Search Console data with Python and pandas, from one day per request to Excel export](/images/infographics/ig-python-and-pandas-seo-reporting-1.webp)

## Step 3: clean the rows in pandas

The API gives you a list of dictionaries where `keys` is a list. Split it into real columns, fix the types and turn CTR into a percentage:

```python
def tidy(raw, dimensions):
    df = raw.copy()
    keys = pd.DataFrame(df['keys'].tolist(), columns=dimensions)
    df = pd.concat([keys, df.drop(columns=['keys'])], axis=1)
    df = df.loc[:, ~df.columns.duplicated()]   # 'date' can appear twice
    df['date'] = pd.to_datetime(df['date'])
    if 'query' in df:
        df['query'] = df['query'].str.strip().str.lower()
    df['clicks'] = df['clicks'].astype(int)
    df['impressions'] = df['impressions'].astype(int)
    df['ctr_pct'] = (df['ctr'] * 100).round(2)
    return df.drop(columns=['ctr'])

raw = fetch_range('sc-domain:example.com', '2026-12-01', '2026-12-14',
                  ['date', 'query', 'brandedClassification'])
df = tidy(raw, ['date', 'query', 'branded'])
```

Once you group rows together, don't average the `ctr` or `position` columns. A query with 10 impressions would count as much as one with 10,000. Recompute CTR from summed clicks and impressions, and weight position by impressions. The impression weighted position is our approximation for a reporting table, not a number the API returns.

## Step 4: a worked example on sample data

The numbers below are **sample data made up for this guide**. They are not from a real site. We use them so you can run the cells and check each output yourself. The fictional shop is "Acme", with one branded query and two non branded ones over four days in two weeks.

```python
rows = [  # SAMPLE DATA, made up for this guide
    ('2026-12-01', 'acme shoes', 'BRANDED', 40, 200, 1.2),
    ('2026-12-01', 'running shoes for flat feet', 'NON_BRANDED', 6, 300, 8.4),
    ('2026-12-01', 'trail shoe sizing', 'NON_BRANDED', 3, 150, 11.0),
    ('2026-12-02', 'acme shoes', 'BRANDED', 38, 190, 1.1),
    ('2026-12-02', 'running shoes for flat feet', 'NON_BRANDED', 9, 320, 7.9),
    ('2026-12-02', 'trail shoe sizing', 'NON_BRANDED', 2, 140, 12.5),
    ('2026-12-08', 'acme shoes', 'BRANDED', 35, 180, 1.3),
    ('2026-12-08', 'running shoes for flat feet', 'NON_BRANDED', 14, 410, 6.2),
    ('2026-12-08', 'trail shoe sizing', 'NON_BRANDED', 5, 160, 9.8),
    ('2026-12-09', 'acme shoes', 'BRANDED', 37, 185, 1.2),
    ('2026-12-09', 'running shoes for flat feet', 'NON_BRANDED', 16, 430, 5.9),
    ('2026-12-09', 'trail shoe sizing', 'NON_BRANDED', 1, 120, 13.1),
]
df = pd.DataFrame(rows, columns=['date', 'query', 'branded',
                                 'clicks', 'impressions', 'position'])
df['date'] = pd.to_datetime(df['date'])
df['week'] = df['date'].dt.to_period('W-SUN').astype(str).str[:10]
```

### Cell: weekly totals with recomputed CTR and position

```python
df['pos_x_impr'] = df['position'] * df['impressions']
weekly = df.groupby(['week', 'query'], as_index=False).agg(
    clicks=('clicks', 'sum'),
    impressions=('impressions', 'sum'),
    pos_x_impr=('pos_x_impr', 'sum'),
)
weekly['ctr_pct'] = (weekly['clicks'] / weekly['impressions'] * 100).round(1)
weekly['position'] = (weekly['pos_x_impr'] / weekly['impressions']).round(1)
weekly = weekly.drop(columns='pos_x_impr')
```

```text
      week                       query  clicks  impressions  ctr_pct  position
2026-11-30                  acme shoes      78          390     20.0       1.2
2026-11-30 running shoes for flat feet      15          620      2.4       8.1
2026-11-30           trail shoe sizing       5          290      1.7      11.7
2026-12-07                  acme shoes      72          365     19.7       1.2
2026-12-07 running shoes for flat feet      30          840      3.6       6.0
2026-12-07           trail shoe sizing       6          280      2.1      11.2
```

### Cell: pivot clicks by query and week

```python
pivot = df.pivot_table(index='query', columns='week',
                       values='clicks', aggfunc='sum')
```

```text
week                         2026-11-30  2026-12-07
query
acme shoes                           78          72
running shoes for flat feet          15          30
trail shoe sizing                     5           6
```

### Cell: branded vs non branded share

This is where `brandedClassification` earns its place. Without it you'd maintain your own list of brand terms. With it, the split is one pivot:

```python
br = df.pivot_table(index='week', columns='branded',
                    values='clicks', aggfunc='sum')
br['non_branded_share_pct'] = (
    br['NON_BRANDED'] / (br['BRANDED'] + br['NON_BRANDED']) * 100
).round(1)
```

```text
branded     BRANDED  NON_BRANDED  non_branded_share_pct
week
2026-11-30       78           20                   20.4
2026-12-07       72           36                   33.3
```

In the sample, total clicks went from 98 to 108 while branded clicks fell. A single total would hide that the growth came entirely from non branded queries. Our explainer on [branded query classification](/branded-query-classification-search-console/) covers why that split changes how you read a report.

### Cell: top movers

Clients care less about raw numbers than about the direction they moved. This function from the first version of this guide still does the job:

```python
def compare_periods(current_df, previous_df, key, metric):
    merged = current_df.merge(
        previous_df, on=key, suffixes=('_now', '_prev'), how='outer'
    ).fillna(0)
    merged[f'{metric}_change'] = merged[f'{metric}_now'] - merged[f'{metric}_prev']
    merged[f'{metric}_pct_change'] = (
        merged[f'{metric}_change'] / merged[f'{metric}_prev'].replace(0, 1) * 100
    ).round(1)
    return merged.sort_values(f'{metric}_change', ascending=False)

weeks = sorted(weekly['week'].unique())
prev = weekly[weekly['week'] == weeks[0]][['query', 'clicks']]
now = weekly[weekly['week'] == weeks[1]][['query', 'clicks']]
movers = compare_periods(now, prev, 'query', 'clicks')
```

```text
                      query  clicks_now  clicks_prev  clicks_change  clicks_pct_change
running shoes for flat feet          30           15             15              100.0
          trail shoe sizing           6            5              1               20.0
                 acme shoes          72           78             -6               -7.7
```

Two guards make it safe on real data. The outer merge keeps queries that appear in only one period, and `fillna(0)` turns their missing side into a zero, because a single blank cell breaks every calculation after it. `replace(0, 1)` stops a division by zero the first time a query shows up with no history. A brand new query then shows a percentage of its click count times 100, so read it as "new" and not as a real percentage.

## Step 5: add GA4 landing page data

Search Console tells you about searches. GA4 tells you what visitors did once they arrived. Google's `google-analytics-data` client pulls landing page sessions in a similar shape:

```python
from google.analytics.data_v1beta import BetaAnalyticsDataClient
from google.analytics.data_v1beta.types import (
    RunReportRequest, DateRange, Dimension, Metric
)

client = BetaAnalyticsDataClient()

def get_ga4_data(property_id, start_date, end_date):
    request = RunReportRequest(
        property=f'properties/{property_id}',
        dimensions=[Dimension(name='landingPage')],
        metrics=[Metric(name='sessions')],
        date_ranges=[DateRange(start_date=start_date, end_date=end_date)],
    )
    response = client.run_report(request)
    return pd.DataFrame([{
        'landing_page': row.dimension_values[0].value,
        'sessions': int(row.metric_values[0].value),
    } for row in response.rows])
```

Add your key event metric to `metrics` using the name the GA4 Data API schema lists for your property. The property ID and a service account with access to it are the only setup; the request stays the same for every client.

Search Console `page` keys are full URLs. Print a few rows of both frames before merging, and if your GA4 landing pages come back as paths, reduce the Search Console URLs to paths first:

```python
from urllib.parse import urlsplit

gsc_pages['landing_page'] = gsc_pages['page'].map(lambda u: urlsplit(u).path)
pages = gsc_pages.merge(ga4_df, on='landing_page', how='left')
pages['sessions'] = pages['sessions'].fillna(0).astype(int)
```

## Step 6: export to Excel and CSV

A finished DataFrame becomes a client ready workbook in a few lines. Give each table its own sheet so every month's file has the same layout, and opening this month's report next to last month's feels familiar:

```python
import matplotlib.pyplot as plt

def write_report(output_path, trend, weekly, movers, br, pages):
    with pd.ExcelWriter(output_path, engine='openpyxl') as writer:
        trend.to_excel(writer, sheet_name='Trend', index=False)
        weekly.to_excel(writer, sheet_name='Query Performance', index=False)
        movers.to_excel(writer, sheet_name='Top Movers', index=False)
        br.to_excel(writer, sheet_name='Branded Split')
        pages.to_excel(writer, sheet_name='Landing Pages', index=False)

def save_trend_chart(trend, output_path):
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.plot(trend['date'], trend['clicks'], marker='o', color='#4a9e24')
    ax.set_title('Organic clicks by day')
    fig.tight_layout()
    fig.savefig(output_path, dpi=150)

weekly.to_csv('query_performance.csv', index=False)
```

CSV is the better format when the data goes into another tool, such as Looker Studio or a database. Excel is better for a person. pandas only handles the numbers, so the same DataFrame can just as easily become an HTML email body, a PDF or a slide.

This table maps each report element to its source:

| Report element | Data source | What it shows the client |
|---|---|---|
| Clicks and impressions trend | Search Console API, `date` only | Whether visibility grew or shrank |
| Top movers | Search Console API plus `compare_periods` | Which queries gained or lost the most clicks |
| Branded split | `brandedClassification` | Whether growth came from people who already know the brand |
| Landing page sessions | GA4 Data API | Which pages carried the organic traffic |
| AI features | `generativeAi` scope | Clicks and impressions from AI Overviews, AI Mode and Discover generative AI |

![Search Analytics API limits: 25,000 rows per request, 50K rows per day per search type, 1,200 queries per minute, 2 to 3 day data delay](/images/infographics/ig-python-and-pandas-seo-reporting-2.webp)

## Step 7: schedule it

A script that someone still has to remember to run has only solved half the problem. A GitHub Actions workflow runs it on a timetable:

```yaml
name: Monthly SEO Report
on:
  schedule:
    - cron: '0 6 4 * *'
jobs:
  build_report:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: pip install -r requirements.txt
      - run: python build_report.py
```

The first version of this guide ran the job on the 1st of the month. Because data typically arrives 2 to 3 days late, a run on the 1st can't see the last days of the previous month yet, so this cron entry runs on the 4th. The full previous month is in, and the report is ready before anyone asks for it.

A few habits keep it reliable:

- Store the service account JSON and property IDs as GitHub Actions secrets, never in the repository.
- Keep one small YAML or JSON config file per client, so one script serves every account.
- Log failures loudly. A report that silently fails to generate is worse than none, because nobody notices until a client asks.
- Keep a dated copy of every report, so you can compare against any past month and not only the previous one.
- Look over each report before it goes out. Automation builds it, but a quick human check catches the occasional odd number from an API.

For a simpler first script that only pulls and saves Search Console data, see our guide to [Search Console data pulls with Python](/google-search-console-data-pulls-with-python/). And if you want to check what the web interface shows for the same filters, our walkthrough of the [Search Console Performance report](/search-console-performance-report/) explains each chart.

## Which report should you build?

Start with the question the client asks most often, then build the smallest report that answers it.

| If the client asks | Build | API settings | Watch out for |
|---|---|---|---|
| "Is search traffic up or down?" | Site trend | `dimensions: ['date']`, no page or query | None; this gives the most accurate totals |
| "Which searches are driving the change?" | Top movers | `['date', 'query']`, one day per request, paged | Some rows are dropped, so don't sum it into a total |
| "Is growth coming from our brand?" | Branded split | Add `brandedClassification` | Available from the November 2026 update |
| "Which pages bring visitors, and what do they do?" | Landing page report | `['date', 'page']` plus GA4 sessions | Match URL formats before merging |
| "How much traffic comes from AI features?" | AI features report | `generativeAi` scope | Clicks, impressions and CTR only, data from May 18, 2026, no position or queries |
| "Do people find us through Lens or Circle to Search?" | Visual search report | `type: 'webMultimodal'` | One search type per request, so pull it separately |

## FAQ about Python and pandas for SEO reporting

### Do I need paid API access for Search Console and GA4?

No. Both APIs are free to use within their standard quotas. For Search Analytics that means 1,200 queries per minute per site and per user, which covers a typical agency reporting workload.

### Why don't my API totals match the Search Console interface?

Usually because the request grouped by `page` or `query`, which can drop some data, and Google says the API doesn't guarantee all rows. For accurate totals, Google recommends leaving `page` and `query` out, so pull totals with only the `date` dimension.

### Can one script handle many clients?

Yes. Loop the pull, clean and export functions over a list of site URLs and property IDs from your config files. Wrap each client in a `try` block and log the client name on failure, so one broken pull doesn't stop the other reports in the same run.

### Why use a script instead of a dashboard tool?

A dashboard works well for live exploration. A scripted report gives you full control over layout, wording and exactly which metrics reach the client, with no subscription cost per seat.
