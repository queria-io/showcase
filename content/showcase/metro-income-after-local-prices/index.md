---
format: 2
title: Adjusted for local prices, Miami has the lowest median household income of the 55 largest US metros
description: Median household income in the Miami metro is $76,527, 41st of the 55 US metros with a million or more people. Prices there run 14.2% above the national average, and after adjusting for them Miami ranks last at $67,016. Kansas City passes New York.
ogDescription: Miami's median household income is $76,527, 41st of the 55 largest US metros. After adjusting for local prices it is $67,016, the lowest of the 55. Kansas City passes New York.
publishedAt: 2026-12-30
language: en
author:
  name: UD
  url: https://udus.dev
tags:
  - United States
  - Household income
  - Cost of living
datasets:
  - queria/us_census
  - queria/bea
sources:
  - title: American Community Survey 5-Year Estimates, 2020-2024
    url: https://www.census.gov/programs-surveys/acs/data/summary-file.html
    publisher: U.S. Census Bureau
  - title: Regional Price Parities by State and Metro Area
    url: https://www.bea.gov/data/prices-inflation/regional-price-parities-state-and-metro-area
    publisher: U.S. Bureau of Economic Analysis
agentHint: Divide median household income (us_census acs.b19013) by the 2024 regional price parity (bea regional.observations, table MARPP, line 1) for every metro in one state, and list the metros by adjusted income with their margins of error
socialAnnounce: |-
  We divided median household income in the 55 largest US metros by local price levels.

  Miami drops from 41st to last. Kansas City passes New York. The top five stay the same.
  Queria publishes Census Bureau and BEA data as tables you can query together.
---

Median household income in the Miami metro area is $76,527, which ranks 41st among the 55 US metro areas with at least a million people. Prices in Miami are 14.2% above the national average, the second-highest level of the 55 after San Francisco. Divide the income by the price level and Miami's median household has $67,016 of national-average buying power, the lowest of the 55. Memphis is next at $71,640.

The same adjustment moves Kansas City from 28th to 17th and New York from 13th to 21st. Kansas City's adjusted income is $90,330 and New York's is $88,309. The top five metros (San Jose, San Francisco, Washington, Boston and Seattle) keep their places. The 55 are in the 50 states and Washington, D.C. San Juan, Puerto Rico, is not included because BEA does not publish a price index for it.

The figures come from two federal sources. Income is the median household income from the Census Bureau's [American Community Survey](https://www.census.gov/programs-surveys/acs/data/summary-file.html) for 2020 to 2024, in 2024 dollars. Prices are the Bureau of Economic Analysis's [regional price parities](https://www.bea.gov/data/prices-inflation/regional-price-parities-state-and-metro-area) for 2024, an index of what households pay for goods, housing, utilities and other services in each metro, where 100 is the national average. Adjusted income here is income divided by that index. It is our calculation and not an official statistic.

## Los Angeles falls 15 places and Kansas City gains 11

Of the 55 large metros, 21 move five or more places when income is adjusted for prices. Nine move down. Six of those are in California or Florida, and the others are New York, Detroit and Las Vegas. Twelve move up, and all but Pittsburgh and Salt Lake City are in the Midwest or the South.

```spec title="Places gained or lost in the ranking of 55 large metros after adjusting income for local prices"
plot:
  - mark: barX
    data: { from: movers }
    x: places_gained
    y: metro
    sort: { y: data }
    fill: { sql: "CASE WHEN places_gained > 0 THEN 'Moved up' ELSE 'Moved down' END" }
    tip: true
  - mark: ruleX
    data: [{}]
    x: 0
    stroke: "#64748b"
  - legend: color
colorDomain: [Moved up, Moved down]
colorRange: ["#2166ac", "#b2182b"]
colorLabel: null
xLabel: Places gained (+) or lost (−)
yLabel: null
xGrid: true
marginLeft: 150
height: 560
```

Los Angeles drops the furthest, from 17th to 32nd. Its median income of $95,958 becomes $84,356 after dividing by a price level 13.8% above the national average. St. Louis, where prices are 5.0% below average, ends up one place ahead at $84,444. The $88 between them is smaller than the survey's margin of error for either metro (±$332 for Los Angeles and ±$738 for St. Louis after adjustment), so the two are effectively tied.

The gap between Kansas City and New York is $2,021, and the margins of error are ±$899 and ±$434. The price index is an estimate too, and BEA does not publish a margin of error for it, so small gaps in the adjusted ranking may not be real differences.

## All 55 metros, before and after

Each row below shows one metro. The gray dot is median household income as published, and the blue dot is the income after dividing by the local price level. A blue dot to the left of the gray one means prices are above the national average.

```spec title="Median household income before and after adjusting for local prices, metros with 1 million or more people"
plot:
  - mark: ruleY
    data: { from: large }
    y: metro
    x1: income
    x2: adjusted_income
    stroke: "#cbd5e1"
    strokeWidth: 2
  - mark: dot
    data: { from: large }
    y: metro
    x: income
    r: 4
    fill: { sql: "'As published'" }
    tip: true
  - mark: dot
    data: { from: large }
    y: metro
    x: adjusted_income
    r: 4
    fill: { sql: "'Adjusted for local prices'" }
    sort: { y: "-x" }
    tip: true
  - legend: color
colorDomain: [As published, Adjusted for local prices]
colorRange: ["#94a3b8", "#2166ac"]
colorLabel: null
xLabel: Median household income (2024 dollars)
yLabel: null
xGrid: true
marginLeft: 170
height: 1200
```

San Jose stays first by a wide margin. Its income of $162,111 becomes $146,477, which is still $29,056 more than second-place San Francisco. San Diego falls from sixth to 13th and Honolulu from seventh to 10th.

Across all 387 metros that have both figures, income and prices rise together (a correlation of 0.79), so the adjustment narrows the range. Before it, the metro at the 90th percentile has 1.60 times the income of the metro at the 10th percentile ($95,520 against $59,592). After it, the ratio is 1.39 ($92,313 against $66,556).

## Housing is where metro price levels differ most

BEA publishes the index in four parts. Among the 55 large metros, the goods index runs from 93.7 to 111.7 and the index for services other than housing and utilities runs from 93.0 to 109.3. The housing index, which is based on rents, runs from 68.3 in Tulsa to 211.9 in San Jose.

```spec title="Price level by component in the 55 large metros (national average = 100)"
plot:
  - mark: ruleX
    data: [{}]
    x: 100
    stroke: "#64748b"
    strokeDasharray: "6,4"
  - mark: dot
    data: { from: components }
    x: index_value
    y: component
    r: 4
    fill: "#2166ac"
    fillOpacity: 0.45
    tip: true
xLabel: Regional price parity, 2024
yLabel: null
xGrid: true
marginLeft: 110
height: 260
```

Miami's goods index is 103.6 and its housing index is 155.6. In Memphis, the metro just above Miami in the adjusted ranking, housing is 79.8. A household that owns its home outright, or has a mortgage fixed years ago, does not pay current rents, so the overall index overstates what that household gives up by living in a high-rent metro. The index fits renters and recent buyers better.

## How a compensation team can use this

- When you set pay for the same role in several metros, compare the offer divided by each metro's price index. An offer of $100,000 in Kansas City (index 92.4) buys what about $121,500 buys in New York (index 112.3).
- Look at the housing index separately when most of the people you are hiring will rent. In the large metros it varies more than three to one, while goods vary by less than 20%.
- The 387-metro table behind this article includes metros under a million people. Their income estimates come with wider margins of error, which are in the same table, so check them before ranking small metros against each other.

## Data sources

Income is table B19013 of the American Community Survey 5-year estimates for 2020 to 2024, published by the U.S. Census Bureau. Price levels are the 2024 regional price parities by metropolitan area from the U.S. Bureau of Economic Analysis, which last updated the table on December 10, 2026. Both were read from Queria on December 25, 2026.

The income figures and the price index come from different agencies in different formats. Queria publishes both with the same metro codes, so the two tables join on one column. You can open the [median household income table](/datasets/queria/us_census/acs/b19013) and the [BEA regional table](/datasets/queria/bea/regional/observations) to check any figure here or to look up the metros you hire in.

```sql id=metros
-- One row per metro area that has both an income estimate and a 2024 price index
WITH rpp AS (
  SELECT
    geo_fips,
    max(CASE WHEN line_code = 1 THEN value END) AS rpp,
    max(CASE WHEN line_code = 2 THEN value END) AS goods,
    max(CASE WHEN line_code = 3 THEN value END) AS housing,
    max(CASE WHEN line_code = 4 THEN value END) AS utilities,
    max(CASE WHEN line_code = 5 THEN value END) AS other_services
  FROM bea.regional.observations
  WHERE table_code = 'MARPP' AND period_start = DATE '2024-01-01'
  GROUP BY geo_fips
)
SELECT
  g.area_code AS cbsa,
  split_part(split_part(replace(replace(g.area_name, 'Urban ', ''), '/Jefferson County', ''), ',', 1), '-', 1)
    || ',' || replace(split_part(g.area_name, ',', 2), ' Metro Area', '') AS metro,
  p.B01003_001E AS population,
  i.B19013_001E AS income,
  i.B19013_001M AS income_moe,
  r.rpp, r.goods, r.housing, r.utilities, r.other_services,
  round(i.B19013_001E / (r.rpp / 100)) AS adjusted_income,
  round(i.B19013_001M / (r.rpp / 100)) AS adjusted_moe
FROM us_census.acs.b19013 i
JOIN us_census.geography.areas g USING (geo_id)
JOIN us_census.acs.b01003 p USING (geo_id)
JOIN rpp r ON r.geo_fips = g.area_code
WHERE g.area_level = 'metropolitan_area' AND i.B19013_001E IS NOT NULL
```

```sql id=large
-- Metros with 1 million or more people, ranked before and after the adjustment
SELECT
  *,
  row_number() OVER (ORDER BY income DESC, metro) AS rank_before,
  row_number() OVER (ORDER BY adjusted_income DESC, metro) AS rank_after,
  row_number() OVER (ORDER BY income DESC, metro)
    - row_number() OVER (ORDER BY adjusted_income DESC, metro) AS places_gained
FROM metros
WHERE population >= 1000000
```

```sql id=movers
SELECT metro, places_gained, rank_before, rank_after, income, adjusted_income, rpp
FROM large
WHERE abs(places_gained) >= 5
ORDER BY places_gained DESC, metro
```

```sql id=components
SELECT metro, component, index_value
FROM (
  SELECT metro, goods AS "Goods", housing AS "Housing", utilities AS "Utilities", other_services AS "Other services"
  FROM large
) UNPIVOT (index_value FOR component IN ("Goods", "Housing", "Utilities", "Other services"))
```

```sql id=spread
-- Not plotted. Backs the figures in the text for all 387 metros
SELECT
  count(*) AS metros,
  count(*) FILTER (WHERE population >= 1000000) AS large_metros,
  round(quantile_cont(income, 0.9)) AS income_p90,
  round(quantile_cont(income, 0.1)) AS income_p10,
  round(quantile_cont(income, 0.9) / quantile_cont(income, 0.1), 2) AS ratio_before,
  round(quantile_cont(adjusted_income, 0.9)) AS adjusted_p90,
  round(quantile_cont(adjusted_income, 0.1)) AS adjusted_p10,
  round(quantile_cont(adjusted_income, 0.9) / quantile_cont(adjusted_income, 0.1), 2) AS ratio_after,
  round(corr(income, rpp), 2) AS corr_income_prices
FROM metros
```
