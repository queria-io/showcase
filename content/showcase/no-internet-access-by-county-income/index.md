---
format: 2
title: In the typical US county with a median household income under $50,000, 15.3% of households have no Internet access at home. At $100,000 or more it is 3.7%
description: Across the 1,597 US counties with at least 10,000 households, the share of households with no Internet access at home falls as county income rises, from a median of 15.3% to 3.7%. Two of the three highest shares are in counties with incomes above $75,000.
ogDescription: The typical county with a median household income under $50,000 has 15.3% of households with no Internet access at home. At $100,000 or more it is 3.7%.
publishedAt: 2026-12-25
language: en
author:
  name: UD
  url: https://udus.dev
tags:
  - United States
  - Internet access
  - Income
datasets:
  - queria/us_census
sources:
  - title: American Community Survey 5-Year Estimates, 2020-2024
    url: https://www.census.gov/programs-surveys/acs/data/summary-file.html
    publisher: U.S. Census Bureau
agentHint: For the counties of one state, list the share of households with no Internet access (us_census acs.b28002) next to median household income (acs.b19013), and show which counties are far above the share that other counties with similar income have.
socialAnnounce: |-
  We compared home Internet access with household income in 1,597 US counties.

  In the typical county with a median income under $50,000, 15.3% of households have no access at home. At $100,000 or more: 3.7%.
  Queria publishes Census Bureau data as tables you can query together.
---

Among US counties with at least 10,000 households, in the 74 where the median household income is under $50,000, the median share of households with no Internet access at home is 15.3%. In the 149 counties where it is $100,000 or more, the median share is 3.7%. For the United States as a whole, counties of every size included, 6.5% of households have no Internet access at home.

Some counties with high incomes have high shares. The three highest shares are in Apache County, Arizona (36.4%), Holmes County, Ohio (34.9%) and LaGrange County, Indiana (32.2%). The median household income is $41,438 in Apache County, $76,140 in Holmes County and $84,487 in LaGrange County, which is above the national median of $80,734.

The figures come from the Census Bureau's [American Community Survey](https://www.census.gov/programs-surveys/acs/data/summary-file.html) 5-year estimates for 2020 to 2024. Table B28002 asks each household whether anyone there can use the Internet at home, and how. This article uses the answer "No Internet access". Households that use the Internet at home without paying for a subscription are a separate answer and are not counted here. The comparison covers the 1,597 counties with at least 10,000 households. Puerto Rico is not included.

## The share with no access falls with each step up in county income

The chart groups the counties by median household income and shows the median county in each group.

```spec title="Median share of households with no Internet access at home, by county median household income"
plot:
  - mark: barX
    data: { from: groups }
    x: median_no_access_pct
    y: income_group
    sort: { y: data }
    fill: "#2166ac"
    tip: true
  - mark: ruleX
    data: [{}]
    x: 6.5
    stroke: "#64748b"
    strokeDasharray: "6,4"
xLabel: Households with no Internet access at home (%), dashed line = United States (6.5%)
yLabel: null
xGrid: true
marginLeft: 150
height: 240
```

| County median household income | Counties | No access | Cellular data plan only | Cable, fiber or DSL |
| --- | --- | --- | --- | --- |
| Under $50,000 | 74 | 15.3% | 17.0% | 58.6% |
| $50,000 to $74,999 | 916 | 9.5% | 13.3% | 68.1% |
| $75,000 to $99,999 | 458 | 5.9% | 10.9% | 76.3% |
| $100,000 or more | 149 | 3.7% | 8.8% | 83.1% |

Each figure is the median of the counties in the group. "Cellular data plan only" is the share of households whose only Internet subscription is a cellular data plan, and "Cable, fiber or DSL" is the share with that kind of subscription, with or without another kind. Nationally 11.5% of households have a cellular data plan only and 75.6% have cable, fiber or DSL.

The kind of connection changes with income as well. The median share of households that rely on a cellular data plan alone is 17.0% in the lowest income group and 8.8% in the highest.

## Counties with similar incomes can differ by more than 25 points

Each dot is a county, placed by its median household income and its share of households with no Internet access.

```spec title="Median household income and share of households with no Internet access, 1,597 counties"
plot:
  - mark: dot
    data: { from: counties }
    x: median_household_income
    y: no_access_pct
    r: 2.5
    fill: "#2166ac"
    fillOpacity: 0.5
    tip: true
xLabel: Median household income ($)
yLabel: Households with no Internet access at home (%)
xGrid: true
yGrid: true
height: 460
```

Across the 1,597 counties the correlation between the two is -0.67. The share is weakly related to the median age of the county, with a correlation of 0.15.

The share is 20% or more in 21 counties. Ten of them have a median household income under $50,000 and two, Holmes County and LaGrange County, have a median household income of $75,000 or more. The share is below 3.0% before rounding in 51 counties, and 39 of those have a median household income of $100,000 or more. The lowest share is 0.5%, in Summit County, Colorado.

Holmes County and LaGrange County are in the same income group as 456 other counties, whose median share is 5.9%. Their shares, 34.9% and 32.2%, are 29 and 26 points higher. These tables do not record why a household has no access, so the data here does not explain the difference.

## The 20 counties with the highest shares are in 13 states

```spec title="Share of households with no Internet access at home, highest 20 of 1,597 counties"
plot:
  - mark: barX
    data: { from: top }
    x: no_access_pct
    y: county
    sort: { y: data }
    fill: income_group
    tip: true
  - mark: ruleX
    data: [{}]
    x: 6.5
    stroke: "#64748b"
    strokeDasharray: "6,4"
  - legend: color
colorDomain: ["Under $50,000", "$50,000 to $74,999", "$75,000 to $99,999"]
colorRange: ["#b2182b", "#94a3b8", "#2166ac"]
colorLabel: County median household income
xLabel: Households with no Internet access at home (%), dashed line = United States (6.5%)
yLabel: null
xGrid: true
marginLeft: 230
height: 520
```

Four of the 20 are in Virginia, and Arizona, Louisiana, New Mexico and South Carolina have two each. Nine have a median household income under $50,000 and nine are between $50,000 and $74,999.

Each estimate has a margin of error. In Apache County the estimate is 7,682 households with no access, plus or minus 404, out of 21,100 households. Check the margin of error before comparing two counties whose shares are close.

The table lists all 1,597 counties.

```spec title="Internet access and household income in 1,597 counties"
input: table
from: counties
```

## How a broadband or digital inclusion program can use this

- Compare a county with others of similar income, not only with the national 6.5%. A county at 10% is close to the median of its group if its median household income is between $50,000 and $74,999, and well above it if its income is $100,000 or more.
- Look at the cellular-only share next to the no-access share. In Dillon County, South Carolina, 24.1% of households have no access and another 28.4% have a cellular data plan as their only subscription.
- Use the same tables for census tracts to see where inside a county the households with no access are.

## Data sources

All figures are from the American Community Survey 5-year estimates for 2020 to 2024, published by the U.S. Census Bureau: table B28002 (presence and types of Internet subscriptions in household), B19013 (median household income) and B01002 (median age). They were read from Queria on December 25, 2026. The estimates are five-year averages from a sample survey, so each has a margin of error, and the tables carry it in the columns ending in M.

Queria publishes the tables with the same geography codes, so they join on one column. You can open the [Internet subscription table](/datasets/queria/us_census/acs/b28002) and the [median household income table](/datasets/queria/us_census/acs/b19013) to check any figure here or to look up your own county.

```sql id=counties
SELECT
  n.area_name AS county,
  split_part(n.area_name, ', ', 2) AS state,
  n.B28002_001E AS households,
  n.B28002_013E AS no_access_households,
  n.B28002_013M AS no_access_households_margin,
  round(100.0 * n.B28002_013E / n.B28002_001E, 1) AS no_access_pct,
  100.0 * n.B28002_013E / n.B28002_001E AS no_access_unrounded,
  round(100.0 * n.B28002_012E / n.B28002_001E, 1) AS access_without_subscription_pct,
  round(100.0 * n.B28002_006E / n.B28002_001E, 1) AS cellular_only_pct,
  round(100.0 * n.B28002_007E / n.B28002_001E, 1) AS wired_broadband_pct,
  i.B19013_001E AS median_household_income,
  a.B01002_001E AS median_age,
  CASE WHEN i.B19013_001E < 50000 THEN 'Under $50,000'
       WHEN i.B19013_001E < 75000 THEN '$50,000 to $74,999'
       WHEN i.B19013_001E < 100000 THEN '$75,000 to $99,999'
       ELSE '$100,000 or more' END AS income_group
FROM us_census.acs.b28002 n
JOIN us_census.acs.b19013 i USING (geo_id)
JOIN us_census.acs.b01002 a USING (geo_id)
WHERE n.area_level = 'county'
  AND n.state_code <> '72'
  AND n.B28002_001E >= 10000
  AND i.B19013_001E IS NOT NULL
ORDER BY no_access_unrounded DESC
```

```sql id=groups
SELECT income_group,
  count(*) AS counties,
  round(median(no_access_unrounded), 1) AS median_no_access_pct,
  round(median(cellular_only_pct), 1) AS median_cellular_only_pct,
  round(median(wired_broadband_pct), 1) AS median_wired_broadband_pct
FROM counties
GROUP BY income_group
ORDER BY min(median_household_income)
```

```sql id=top
SELECT county, households, no_access_households, no_access_households_margin, no_access_pct, cellular_only_pct, wired_broadband_pct, median_household_income, median_age, income_group
FROM counties
ORDER BY no_access_unrounded DESC
LIMIT 20
```

```sql id=summary
-- Not plotted. Supports the counts, correlations and national figures in the text.
SELECT
  count(*) AS counties,
  round(median(no_access_unrounded), 1) AS median_no_access_pct,
  count(*) FILTER (WHERE no_access_unrounded >= 20) AS twenty_or_more,
  count(*) FILTER (WHERE no_access_unrounded >= 20 AND median_household_income < 50000) AS twenty_or_more_income_under_50k,
  count(*) FILTER (WHERE no_access_unrounded >= 20 AND median_household_income >= 75000) AS twenty_or_more_income_75k,
  count(*) FILTER (WHERE no_access_unrounded < 3) AS under_three,
  count(*) FILTER (WHERE no_access_unrounded < 3 AND median_household_income >= 100000) AS under_three_income_100k,
  round(min(no_access_unrounded), 1) AS lowest_no_access_pct,
  round(corr(no_access_unrounded, median_household_income), 2) AS corr_income,
  round(corr(no_access_unrounded, median_age), 2) AS corr_age,
  round(corr(cellular_only_pct, median_household_income), 2) AS corr_cellular_income,
  round(corr(wired_broadband_pct, median_household_income), 2) AS corr_wired_income,
  (SELECT round(100.0 * B28002_013E / B28002_001E, 1) FROM us_census.acs.b28002 WHERE area_level = 'nation') AS us_no_access_pct,
  (SELECT round(100.0 * B28002_006E / B28002_001E, 1) FROM us_census.acs.b28002 WHERE area_level = 'nation') AS us_cellular_only_pct,
  (SELECT round(100.0 * B28002_007E / B28002_001E, 1) FROM us_census.acs.b28002 WHERE area_level = 'nation') AS us_wired_broadband_pct,
  (SELECT B19013_001E FROM us_census.acs.b19013 WHERE area_level = 'nation') AS us_median_household_income
FROM counties
```
