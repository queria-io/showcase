---
format: 2
title: The median home in Brooklyn is worth 11.3 times the median household income. In St. Lawrence County, New York, it is 1.9 times
description: Across 615 US counties with 100,000 or more people, the median home value ranges from 1.9 to 11.3 times the median household income. The national figure is 4.1. Of the 57 counties at 6 or more, 22 are in California.
ogDescription: Home value is 11.3 times household income in Brooklyn and 1.9 times in St. Lawrence County, both in New York State. Nationally it is 4.1 times.
publishedAt: 2026-12-25
language: en
author:
  name: UD
  url: https://udus.dev
tags:
  - United States
  - Housing
  - Home prices
datasets:
  - queria/us_census
sources:
  - title: American Community Survey 5-Year Estimates, 2020-2024
    url: https://www.census.gov/programs-surveys/acs/data/summary-file.html
    publisher: U.S. Census Bureau
agentHint: For the counties of one state, divide median home value (us_census acs.b25077) by median household income (acs.b19013) and list the counties by the ratio, with the share of households that own their home (acs.b25003).
socialAnnounce: |-
  We divided median home value by median household income in 615 US counties.

  Brooklyn: 11.3 times. St. Lawrence County, in the same state: 1.9 times. The US figure is 4.1.
  Queria publishes Census Bureau data as tables you can query together.
---

In Kings County, New York, which is Brooklyn, the median owner-occupied home is valued at $905,000 and the median household income is $80,263, a ratio of 11.3. In St. Lawrence County, in the same state, the median home is valued at $121,900 and the ratio is 1.9. For the United States as a whole it is 4.1.

Those two are the highest and lowest of the 615 counties with at least 100,000 people. The ratio is 6 or more in 57 counties, and 22 of them are in California. It is under 3 in 104 counties, 52 of which are in Illinois, Pennsylvania, Ohio or New York.

Both figures come from the Census Bureau's [American Community Survey](https://www.census.gov/programs-surveys/acs/data/summary-file.html) 5-year estimates for 2020 to 2024. Home value is the owner's own estimate of what the home would sell for, for owner-occupied homes only (table B25077), and is not a sale price. Household income is the median for all households in the county, renters included (table B19013). Puerto Rico is not included.

## California has nine of the 15 highest ratios, and three New York City boroughs lead the list

The chart shows the 15 counties with the highest ratio and the 15 with the lowest.

```spec title="Median home value divided by median household income, highest 15 and lowest 15 of 615 counties"
plot:
  - mark: barX
    data: { from: ends }
    x: value_to_income
    y: county
    sort: { y: data }
    fill: state_group
    tip: true
  - mark: ruleX
    data: [{}]
    x: 4.1
    stroke: "#64748b"
    strokeDasharray: "6,4"
  - legend: color
colorDomain: [California, New York, Other states]
colorRange: ["#2166ac", "#b2182b", "#94a3b8"]
colorLabel: null
xLabel: Median home value as a multiple of median household income, dashed line = United States (4.1)
yLabel: null
xGrid: true
marginLeft: 240
height: 640
```

Kings County (11.3), Bronx County (10.9) and New York County, which is Manhattan (10.5), are the top three. Marin (10.1), San Francisco (9.9) and San Mateo (9.8) counties in California follow. In the Bronx the median home value, $529,500, is lower than Brooklyn's $905,000, and the ratio is high because the median household income is $48,676.

All 36 California counties in the comparison are above the national ratio. The lowest in the state is 4.6, in Kings and Tulare counties.

Six of the 15 lowest ratios are in Illinois and three are in New York State. In Macon County, Illinois, the median home is valued at $127,300 and the median household income is $62,666, a ratio of 2.0.

## A high home value does not always mean a high ratio

Each dot is a county, placed by its median household income and its median home value.

```spec title="Median household income and median home value, 615 counties"
plot:
  - mark: dot
    data: { from: counties }
    x: median_household_income
    y: median_home_value
    r: 3
    fill: state_group
    fillOpacity: 0.7
    tip: true
  - legend: color
colorDomain: [California, New York, Other states]
colorRange: ["#2166ac", "#b2182b", "#94a3b8"]
colorLabel: null
xLabel: Median household income ($)
yLabel: Median home value ($)
xGrid: true
yGrid: true
height: 460
```

The ratio is closely tied to home value, with a correlation of 0.87, and only loosely to income (0.37). Counties with similar home values can still have very different ratios. In Loudoun County, Virginia, the median home is valued at $743,800 and the median household income is $181,765, so the ratio is 4.1, which rounds to the same figure as the national one. In Los Angeles County the median home value is $834,200 and the median household income is $90,112, a ratio of 9.3.

## Fewer households own their home where the ratio is high

In the 57 counties with a ratio of 6 or more, the median share of households that own their home is 59.8%. In the 104 counties under 3 it is 70.0%. In Brooklyn 29.5% of households own their home, in the Bronx 20.1% and in Manhattan 25.1%.

This matters for reading the ratio. Home value describes the homes of owners and income describes all households, so in a county where few households own, the two medians describe different groups of people.

```spec title="Home value, household income and ownership in 615 counties"
input: table
from: counties
```

## How a lender or housing analyst can use this

- Compare a county with the national ratio of 4.1 before comparing prices. Loudoun County's homes are valued at more than twice the national median, and its ratio rounds to the same 4.1.
- Check the ownership share next to the ratio. In four of the 615 counties fewer than a third of households own their home, and there the home value describes a minority of households.
- Use the same two tables for census tracts to see how the ratio varies inside a county.

## Data sources

All figures are from the American Community Survey 5-year estimates for 2020 to 2024, published by the U.S. Census Bureau: table B25077 (median value of owner-occupied homes), B19013 (median household income), B25003 (tenure) and B01003 (total population). They were read from Queria on December 25, 2026. The estimates are five-year averages from a sample survey, so each has a margin of error, and the tables carry it in the columns ending in M.

Queria publishes the tables with the same geography codes, so they join on one column. You can open the [home value table](/datasets/queria/us_census/acs/b25077) and the [median household income table](/datasets/queria/us_census/acs/b19013) to check any figure here or to look up your own county.

```sql id=counties
SELECT
  h.area_name AS county,
  split_part(h.area_name, ', ', 2) AS state,
  p.B01003_001E AS population,
  h.B25077_001E AS median_home_value,
  i.B19013_001E AS median_household_income,
  round(h.B25077_001E * 1.0 / i.B19013_001E, 1) AS value_to_income,
  h.B25077_001E * 1.0 / i.B19013_001E AS ratio_unrounded,
  round(100.0 * t.B25003_002E / t.B25003_001E, 1) AS owner_occupied_pct,
  CASE split_part(h.area_name, ', ', 2) WHEN 'California' THEN 'California' WHEN 'New York' THEN 'New York' ELSE 'Other states' END AS state_group
FROM us_census.acs.b25077 h
JOIN us_census.acs.b19013 i USING (geo_id)
JOIN us_census.acs.b01003 p USING (geo_id)
JOIN us_census.acs.b25003 t USING (geo_id)
WHERE h.area_level = 'county'
  AND h.state_code <> '72'
  AND p.B01003_001E >= 100000
  AND h.B25077_001E IS NOT NULL
ORDER BY ratio_unrounded DESC
```

```sql id=ends
SELECT county, state_group, value_to_income, median_home_value, median_household_income, owner_occupied_pct
FROM (
  SELECT *,
    row_number() OVER (ORDER BY ratio_unrounded DESC) AS from_top,
    row_number() OVER (ORDER BY ratio_unrounded) AS from_bottom
  FROM counties
)
WHERE from_top <= 15 OR from_bottom <= 15
ORDER BY ratio_unrounded DESC
```

```sql id=summary
-- Not plotted. Supports the counts, correlations and medians in the text.
SELECT
  count(*) AS counties,
  median(value_to_income) AS median_ratio,
  count(*) FILTER (WHERE ratio_unrounded >= 6) AS six_or_more,
  count(*) FILTER (WHERE ratio_unrounded >= 6 AND state = 'California') AS six_or_more_california,
  count(*) FILTER (WHERE state = 'California') AS california_counties,
  min(value_to_income) FILTER (WHERE state = 'California') AS lowest_ratio_california,
  count(*) FILTER (WHERE ratio_unrounded < 3) AS under_three,
  count(*) FILTER (WHERE ratio_unrounded < 3 AND state IN ('Illinois', 'Pennsylvania', 'Ohio', 'New York')) AS under_three_il_pa_oh_ny,
  count(*) FILTER (WHERE ratio_unrounded < 3 AND state = 'New York') AS under_three_new_york,
  count(*) FILTER (WHERE owner_occupied_pct < 33.3) AS owner_share_under_a_third,
  round(corr(value_to_income, median_home_value), 2) AS corr_ratio_home_value,
  round(corr(value_to_income, median_household_income), 2) AS corr_ratio_income,
  round(corr(value_to_income, owner_occupied_pct), 2) AS corr_ratio_owner_share,
  round(median(owner_occupied_pct) FILTER (WHERE ratio_unrounded >= 6), 1) AS median_owner_share_six_or_more,
  round(median(owner_occupied_pct) FILTER (WHERE ratio_unrounded < 3), 1) AS median_owner_share_under_three
FROM counties
```

```sql id=nation
-- Not plotted. Supports the national ratio.
SELECT h.B25077_001E AS median_home_value, i.B19013_001E AS median_household_income,
  round(h.B25077_001E * 1.0 / i.B19013_001E, 1) AS value_to_income
FROM us_census.acs.b25077 h
JOIN us_census.acs.b19013 i USING (geo_id)
WHERE h.area_level = 'nation'
```
