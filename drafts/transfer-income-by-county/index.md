---
format: 2
title: Government transfers are 59.5% of personal income in Martin County, Kentucky, against 18.2% across the US
description: In 119 US counties with 10,000 or more people, transfers such as Social Security and Medicaid are at least 40% of personal income, and 28 of them are in Kentucky. The share is tied to low income far more closely than to age.
ogDescription: Transfers are 59.5% of personal income in Martin County, Kentucky, and 18.2% nationally. Sumter County, Florida (median age 68.5) and Hidalgo County, Texas (30.5) both come to 33%.
publishedAt: 2026-12-25
language: en
author:
  name: UD
  url: https://udus.dev
tags:
  - United States
  - Personal income
  - Social Security
datasets:
  - queria/bea
  - queria/us_census
sources:
  - title: Personal Income by County, Metro, and Other Areas
    url: https://www.bea.gov/data/income-saving/personal-income-county-metro-and-other-areas
    publisher: U.S. Bureau of Economic Analysis
  - title: American Community Survey 5-Year Estimates, 2020-2024
    url: https://www.census.gov/programs-surveys/acs/data/summary-file.html
    publisher: U.S. Census Bureau
agentHint: For the counties of one state, divide personal current transfer receipts by personal income (bea regional.observations, table CAINC4, lines 47 and 10, year 2024) and list the result next to median age (us_census acs.b01002) and median household income (acs.b19013).
socialAnnounce: |-
  We computed the share of personal income that comes from government transfers in 2,360 US counties.

  It is 59.5% in Martin County, Kentucky, and 18.2% nationally. The share is higher where household income is lower, and only weakly related to median age.
  Queria publishes BEA and Census Bureau data as tables you can query together.
---

In Martin County, Kentucky, 59.5% of all personal income in 2024 was government transfers: Social Security, Medicare, Medicaid, unemployment insurance, veterans' benefits and similar payments. Across the United States the share was 18.2%. Among the 2,360 counties with at least 10,000 people, transfers were 40% or more of personal income in 119, and 28 of those are in Kentucky.

The share is tied to how low a county's income is far more closely than to how old its residents are. Its correlation with median household income is -0.81, and with median age 0.31. Sumter County, Florida, where the median age is 68.5, and Hidalgo County, Texas, where it is 30.5, both have a share of 33%.

Transfers and personal income are from the Bureau of Economic Analysis's [county personal income accounts](https://www.bea.gov/data/income-saving/personal-income-county-metro-and-other-areas) for 2024. Personal income is everything residents receive: pay, business income, dividends, interest, rent and transfers. Transfers are counted at what the government pays, so Medicare and Medicaid are the cost of the care, not cash in hand. Median age and median household income are from the Census Bureau's [American Community Survey](https://www.census.gov/programs-surveys/acs/data/summary-file.html) 5-year estimates for 2020 to 2024.

## Fifteen of the 20 counties with the highest share are in Kentucky or West Virginia

The chart shows the 20 counties where transfers are the largest share of personal income.

```spec title="Government transfers as a share of personal income in 2024, highest 20 counties with 10,000 or more people"
plot:
  - mark: barX
    data: { from: top }
    x: transfer_pct
    y: county
    sort: { y: data }
    fill: state_group
    tip: true
  - mark: ruleX
    data: [{}]
    x: 18.2
    stroke: "#64748b"
    strokeDasharray: "6,4"
  - legend: color
colorDomain: [Kentucky, Other states]
colorRange: ["#b2182b", "#94a3b8"]
colorLabel: null
xLabel: Transfers as % of personal income, dashed line = United States (18.2%)
yLabel: null
xGrid: true
marginLeft: 220
height: 520
```

The eight highest are all in Kentucky, led by Martin County (59.5%). Magoffin County, Kentucky, and McDowell County, West Virginia, follow at 53.1%. Thirteen of the 20 are in Kentucky and two in West Virginia. The median age in these 20 counties ranges from 36.3 in Holmes County, Mississippi, to 57.6 in Sierra County, New Mexico, and the median household income is below $48,000 in every one.

The dollar amounts are high as well. Transfers came to $23,266 per resident in Martin County and $25,453 in Harlan County, against $13,372 per person nationally. They are a large share because the rest of income is small: total personal income per person was $39,072 in Martin County.

At the other end, transfers were under 10% of personal income in 52 counties. The lowest share is 1.7%, in Teton County, Wyoming, where personal income per person was $556,913.

## The share falls steadily as household income rises

Each dot is a county, placed by its median household income and the transfer share of its personal income.

```spec title="Median household income and transfers as a share of personal income, 2,360 counties"
plot:
  - mark: dot
    data: { from: counties }
    x: median_household_income
    y: transfer_pct
    r: 2
    fill: age_group
    fillOpacity: 0.5
    tip: true
  - legend: color
colorDomain: [Median age under 35, Median age 35 to 44, Median age 45 or older]
colorRange: ["#2166ac", "#94a3b8", "#b2182b"]
colorLabel: null
xLabel: Median household income, 2020-2024 ($)
yLabel: Transfers as % of personal income, 2024
xGrid: true
yGrid: true
height: 460
```

In the 230 counties where median household income is under $50,000, the median transfer share is 38.1%. In the 153 counties where it is $100,000 or more, the median share is 13.2%. Part of this is arithmetic: where income is low, the amount the transfers are divided by is smaller.

## Older counties receive more dollars per person, and that does not always mean a higher share

This chart places the same counties by median age.

```spec title="Median age and transfers as a share of personal income, 2,360 counties"
plot:
  - mark: dot
    data: { from: counties }
    x: median_age
    y: transfer_pct
    r: 2
    fill: "#2166ac"
    fillOpacity: 0.4
    tip: true
xLabel: Median age, 2020-2024
yLabel: Transfers as % of personal income, 2024
xGrid: true
yGrid: true
height: 420
```

Counties with a median age of 45 or older have a median transfer share of 30.7%, and counties with a median age under 35 have a median share of 21.7%. Median age is more closely correlated with dollars per person (0.59) than with the share (0.31). The median was $17,079 per person in counties with a median age of 45 or older and $11,897 in counties with a median age under 35.

Sumter County, Florida, has the highest median age of the 2,360 counties, 68.5, and received $26,881 per person in transfers, twice the national figure. Its personal income per person was $81,107, so the share was 33.1%. Hidalgo County, Texas, received $11,372 per person, less than the national figure, and its personal income per person was $34,493, so the share was 33.0%.

```spec title="Transfers, income and age in 2,360 counties"
input: table
from: counties
```

## How a county budget or economic development office can use this

- Report dollars per person next to the share. Sumter and Hidalgo counties have almost the same share and very different amounts.
- Compare your county with counties of similar household income. Most of the variation in the share goes with income.
- Use the share to see how much of residents' income is transfers and not earnings, dividends, interest or rent. In Martin County it is more than half.

## Data sources

Transfers, personal income and population are from table CAINC4 of the Bureau of Economic Analysis's county personal income accounts for 2024. Median age (table B01002) and median household income (B19013) are from the American Community Survey 5-year estimates for 2020 to 2024, published by the U.S. Census Bureau. Both were read from Queria on December 25, 2026. Counties with fewer than 10,000 people are left out. Areas that BEA reports under a combined code, such as some Virginia cities and their neighboring counties, do not match a Census Bureau county and are not in the comparison.

Queria publishes the BEA and Census Bureau tables with the same county codes, so they join on one column. You can open the [BEA regional table](/datasets/queria/bea/regional/observations) and the [median age table](/datasets/queria/us_census/acs/b01002) to check any figure here or to look up your own county.

```sql id=counties
WITH bea AS (
  SELECT geo_fips,
    max(value) FILTER (WHERE line_code = '10') AS personal_income,
    max(value) FILTER (WHERE line_code = '47') AS transfers,
    max(value) FILTER (WHERE line_code = '20') AS population
  FROM bea.regional.observations
  WHERE table_code = 'CAINC4' AND line_code IN ('10', '47', '20')
    AND frequency = 'annual' AND period_start = DATE '2024-01-01'
  GROUP BY geo_fips
)
SELECT
  a.area_name AS county,
  split_part(a.area_name, ', ', 2) AS state,
  b.population,
  round(100.0 * b.transfers / b.personal_income, 1) AS transfer_pct,
  round(b.transfers * 1000 / b.population) AS transfers_per_person,
  round(b.personal_income * 1000 / b.population) AS income_per_person,
  a.B01002_001E AS median_age,
  i.B19013_001E AS median_household_income,
  CASE WHEN a.B01002_001E >= 45 THEN 'Median age 45 or older'
       WHEN a.B01002_001E < 35 THEN 'Median age under 35'
       ELSE 'Median age 35 to 44' END AS age_group
FROM bea b
JOIN us_census.acs.b01002 a ON a.area_level = 'county' AND a.area_code = b.geo_fips
JOIN us_census.acs.b19013 i USING (geo_id)
WHERE b.population >= 10000 AND b.transfers IS NOT NULL
ORDER BY transfer_pct DESC, county
```

```sql id=top
SELECT county, transfer_pct, transfers_per_person, income_per_person, median_age, median_household_income,
  CASE WHEN state = 'Kentucky' THEN 'Kentucky' ELSE 'Other states' END AS state_group
FROM counties
ORDER BY transfer_pct DESC, county
LIMIT 20
```

```sql id=summary
-- Not plotted. Supports the counts, medians and correlations in the text.
SELECT
  count(*) AS counties,
  median(transfer_pct) AS median_transfer_pct,
  count(*) FILTER (WHERE transfer_pct >= 40) AS forty_or_more,
  count(*) FILTER (WHERE transfer_pct >= 40 AND state = 'Kentucky') AS forty_or_more_kentucky,
  count(*) FILTER (WHERE transfer_pct < 10) AS under_ten,
  round(corr(transfer_pct, median_household_income), 2) AS corr_share_income,
  round(corr(transfer_pct, median_age), 2) AS corr_share_age,
  round(corr(transfers_per_person, median_age), 2) AS corr_dollars_age,
  round(corr(transfers_per_person, median_household_income), 2) AS corr_dollars_income,
  round(median(transfer_pct) FILTER (WHERE median_household_income < 50000), 1) AS median_share_income_under_50k,
  count(*) FILTER (WHERE median_household_income < 50000) AS counties_income_under_50k,
  round(median(transfer_pct) FILTER (WHERE median_household_income >= 100000), 1) AS median_share_income_100k_or_more,
  count(*) FILTER (WHERE median_household_income >= 100000) AS counties_income_100k_or_more,
  round(median(transfer_pct) FILTER (WHERE median_age >= 45), 1) AS median_share_age_45_or_older,
  round(median(transfer_pct) FILTER (WHERE median_age < 35), 1) AS median_share_age_under_35,
  round(median(transfers_per_person) FILTER (WHERE median_age >= 45)) AS median_dollars_age_45_or_older,
  round(median(transfers_per_person) FILTER (WHERE median_age < 35)) AS median_dollars_age_under_35
FROM counties
```

```sql id=nation
-- Not plotted. Supports the national share and the national amount per person.
SELECT
  round(100.0 * max(value) FILTER (WHERE line_code = '47') / max(value) FILTER (WHERE line_code = '10'), 1) AS us_transfer_pct,
  round(max(value) FILTER (WHERE line_code = '47') * 1000 / max(value) FILTER (WHERE line_code = '20')) AS us_transfers_per_person
FROM bea.regional.observations
WHERE table_code = 'CAINC4' AND geo_fips = '00000' AND line_code IN ('10', '47', '20')
  AND frequency = 'annual' AND period_start = DATE '2024-01-01'
```
