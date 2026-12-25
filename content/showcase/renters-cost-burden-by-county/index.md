---
format: 2
title: In Osceola County, Florida, 65% of renters spend 30% or more of income on rent. In San Francisco, 40% do
description: Among 393 US counties with at least 20,000 renter households, seven of the ten with the highest share of cost-burdened renters are in Florida. San Francisco has the fourth-highest median rent and the third-lowest share.
ogDescription: 65.4% of renters in Osceola County, Florida, spend 30% or more of income on rent. In San Francisco, where the median rent is $2,476, the share is 39.6%.
publishedAt: 2026-12-25
language: en
author:
  name: UD
  url: https://udus.dev
tags:
  - United States
  - Housing
  - Rent
datasets:
  - queria/us_census
sources:
  - title: American Community Survey 5-Year Estimates, 2020-2024
    url: https://www.census.gov/programs-surveys/acs/data/summary-file.html
    publisher: U.S. Census Bureau
agentHint: For every county in one state, compute the share of renter households paying 30% or more of income on rent (us_census acs.b25070) and list it next to median gross rent (acs.b25064) and median household income (acs.b19013).
socialAnnounce: |-
  We ranked 393 US counties by the share of renters who spend 30% or more of income on rent.

  Seven of the top ten are in Florida. San Francisco, with the fourth-highest rent, is third from the bottom.
  Queria publishes Census Bureau data as tables you can query together.
---

In Osceola County, Florida, 65.4% of renter households spend 30% or more of their income on rent and utilities. In San Francisco the share is 39.6%, although the median rent there is $2,476 a month against $1,746 in Osceola. Across the United States the share is 51.1%, and 25.9% of renter households spend half their income or more.

Among the 393 counties with at least 20,000 renter households, seven of the ten with the highest share are in Florida. Counties where rent is high are not reliably the ones where renters are stretched. The share follows rent measured against local income much more closely than it follows rent in dollars.

The figures come from the Census Bureau's [American Community Survey](https://www.census.gov/programs-surveys/acs/data/summary-file.html) 5-year estimates for 2020 to 2024. The survey reports gross rent, which is contract rent plus utilities the renter pays, as a percentage of household income over the previous 12 months (table B25070). A household that spends 30% or more is called cost-burdened in this article, the threshold the Department of Housing and Urban Development uses. Households for which the percentage could not be computed, which are those paying no cash rent and those reporting no income or a net loss, are left out of the denominator. Puerto Rico is not included.

## Seven of the ten counties with the highest share are in Florida

The chart shows the 15 counties with the highest share of cost-burdened renters and the 15 with the lowest.

```spec title="Share of renter households spending 30% or more of income on rent, highest 15 and lowest 15 of 393 counties"
plot:
  - mark: barX
    data: { from: ends }
    x: burdened_pct
    y: county
    sort: { y: data }
    fill: state_group
    tip: true
  - mark: ruleX
    data: [{}]
    x: 51.1
    stroke: "#64748b"
    strokeDasharray: "6,4"
  - legend: color
colorDomain: [Florida, California, Other states]
colorRange: ["#b2182b", "#2166ac", "#94a3b8"]
colorLabel: null
xLabel: Renter households spending 30% or more of income on rent (%), dashed line = United States (51.1%)
yLabel: null
xGrid: true
marginLeft: 230
height: 640
```

Osceola, St. Lucie, Broward and Miami-Dade counties are the top four, all between 64.4% and 65.4%. Of the 27 Florida counties in the comparison, 11 are at 60% or higher, out of 21 such counties nationwide. The lowest share in Florida is 49.9%, in Clay County.

Alachua County in Florida, Brazos County in Texas and Monroe County in Indiana are home to large universities. Students who rent off campus and have little income count as cost-burdened households, which raises the share in counties like these.

At the other end, 32.7% of renters in Benton County, Arkansas, are cost-burdened, the lowest share of the 393. Eleven of the bottom 15 have a median rent under $1,300. San Francisco and Arlington County, Virginia, are also in the bottom 15, with median rents of $2,476 and $2,322.

## High rent does not mean a high share of burdened renters

Each dot is a county, placed by its median gross rent and its share of cost-burdened renters.

```spec title="Median gross rent and share of cost-burdened renters, 393 counties"
plot:
  - mark: dot
    data: { from: counties }
    x: median_rent
    y: burdened_pct
    r: 3.5
    fill: state_group
    fillOpacity: 0.7
    tip: true
  - legend: color
colorDomain: [Florida, California, Other states]
colorRange: ["#b2182b", "#2166ac", "#94a3b8"]
colorLabel: null
xLabel: Median gross rent ($ a month)
yLabel: Renters spending 30% or more of income on rent (%)
xGrid: true
yGrid: true
height: 420
```

The correlation between the two is 0.28. Of the 34 counties where the median rent is $2,000 or more, 13 have fewer than half of renters cost-burdened. Of the 78 counties where it is under $1,100, 24 have half or more. San Francisco has the fourth-highest median rent of the 393 counties and the third-lowest share of cost-burdened renters. In Bronx County, New York, the median rent is $1,458 and the share is 60.1%.

## Rent measured against local income follows the share more closely

The next chart replaces rent in dollars with a year of median rent as a percentage of the county's median household income.

```spec title="A year of median rent as a share of median household income, and share of cost-burdened renters, 393 counties"
plot:
  - mark: dot
    data: { from: counties }
    x: rent_to_income_pct
    y: burdened_pct
    r: 3.5
    fill: state_group
    fillOpacity: 0.7
    tip: true
  - legend: color
colorDomain: [Florida, California, Other states]
colorRange: ["#b2182b", "#2166ac", "#94a3b8"]
colorLabel: null
xLabel: Twelve months of median rent as % of median household income
yLabel: Renters spending 30% or more of income on rent (%)
xGrid: true
yGrid: true
height: 420
```

The correlation rises to 0.71. A year of median rent is 28.8% of median household income in Osceola County and 30.6% in Miami-Dade. In San Francisco it is 21.1%, because the median household income there is $140,970, and in Benton County it is 16.4%. The Bronx has the highest ratio of the counties named here, 35.9%, with a median household income of $48,676.

The income in this ratio is the median for all households in the county, owners included. It is not the income of renters, so the ratio is only a rough guide to what a typical renter pays. Rockland County, New York, shows the limit of the measure: its median household income is $109,959, yet 62.5% of its renters are cost-burdened.

```spec title="Renters, rent and income in 393 counties"
input: table
from: counties
```

## How a housing agency can use this

- Compare your county with counties of similar rent. Among the counties with a median rent between $1,700 and $1,800, the share of cost-burdened renters ranges from 47.8% to 65.4%.
- Report the share spending half or more of income alongside the 30% figure. In Osceola County it is 35.2%, and in Benton County 13.1%.
- Check for a large student population before comparing a county with its neighbors.

## Data sources

All figures are from the American Community Survey 5-year estimates for 2020 to 2024, published by the U.S. Census Bureau: table B25070 (gross rent as a percentage of household income), B25064 (median gross rent) and B19013 (median household income). They were read from Queria on December 25, 2026. The estimates are five-year averages from a sample survey, so each has a margin of error, and the tables carry it in the columns ending in M.

Queria publishes the three tables with the same geography codes, from the nation down to block groups, so they join on one column. You can open the [rent burden table](/datasets/queria/us_census/acs/b25070) and the [median rent table](/datasets/queria/us_census/acs/b25064) to check any figure here or to run the same comparison for the tracts in your county.

```sql id=counties
SELECT
  r.area_name AS county,
  split_part(r.area_name, ', ', 2) AS state,
  CASE split_part(r.area_name, ', ', 2)
    WHEN 'Florida' THEN 'Florida'
    WHEN 'California' THEN 'California'
    ELSE 'Other states'
  END AS state_group,
  r.B25070_001E AS renter_households,
  round(100.0 * (r.B25070_007E + r.B25070_008E + r.B25070_009E + r.B25070_010E)
    / (r.B25070_001E - r.B25070_011E), 1) AS burdened_pct,
  round(100.0 * r.B25070_010E / (r.B25070_001E - r.B25070_011E), 1) AS severely_burdened_pct,
  g.B25064_001E AS median_rent,
  i.B19013_001E AS median_household_income,
  round(100.0 * g.B25064_001E * 12 / i.B19013_001E, 1) AS rent_to_income_pct
FROM us_census.acs.b25070 r
JOIN us_census.acs.b25064 g USING (geo_id)
JOIN us_census.acs.b19013 i USING (geo_id)
WHERE r.area_level = 'county'
  AND r.state_code <> '72'
  AND r.B25070_001E >= 20000
ORDER BY burdened_pct DESC, county
```

```sql id=ends
SELECT county, state_group, burdened_pct, severely_burdened_pct, median_rent, median_household_income
FROM (
  SELECT *,
    row_number() OVER (ORDER BY burdened_pct DESC, county) AS from_top,
    row_number() OVER (ORDER BY burdened_pct, county) AS from_bottom
  FROM counties
)
WHERE from_top <= 15 OR from_bottom <= 15
ORDER BY burdened_pct DESC, county
```

```sql id=summary
-- Not plotted. Supports the counts and correlations in the text.
SELECT
  count(*) AS counties,
  median(burdened_pct) AS median_burdened_pct,
  count(*) FILTER (WHERE burdened_pct >= 50) AS half_or_more,
  count(*) FILTER (WHERE burdened_pct >= 60) AS sixty_or_more,
  count(*) FILTER (WHERE state = 'Florida') AS florida_counties,
  count(*) FILTER (WHERE state = 'Florida' AND burdened_pct >= 60) AS florida_sixty_or_more,
  count(*) FILTER (WHERE median_rent >= 2000) AS rent_2000_or_more,
  count(*) FILTER (WHERE median_rent >= 2000 AND burdened_pct < 50) AS rent_2000_under_half,
  count(*) FILTER (WHERE median_rent < 1100) AS rent_under_1100,
  count(*) FILTER (WHERE median_rent < 1100 AND burdened_pct >= 50) AS rent_under_1100_half_or_more,
  min(burdened_pct) FILTER (WHERE median_rent BETWEEN 1700 AND 1800) AS lowest_share_rent_1700_1800,
  max(burdened_pct) FILTER (WHERE median_rent BETWEEN 1700 AND 1800) AS highest_share_rent_1700_1800,
  count(*) FILTER (WHERE median_rent < 1300 AND burdened_pct <= 42.1) AS bottom_15_rent_under_1300,
  round(corr(burdened_pct, median_rent), 2) AS corr_with_rent,
  round(corr(burdened_pct, rent_to_income_pct), 2) AS corr_with_rent_to_income
FROM counties
```

```sql id=nation
-- Not plotted. Supports the national share in the text.
SELECT
  B25070_001E AS renter_households,
  B25070_011E AS not_computed,
  B25070_007E + B25070_008E + B25070_009E + B25070_010E AS burdened,
  B25070_010E AS severely_burdened,
  round(100.0 * (B25070_007E + B25070_008E + B25070_009E + B25070_010E) / (B25070_001E - B25070_011E), 1) AS burdened_pct,
  round(100.0 * B25070_010E / (B25070_001E - B25070_011E), 1) AS severely_burdened_pct
FROM us_census.acs.b25070
WHERE area_level = 'nation'
```
