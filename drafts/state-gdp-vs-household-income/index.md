---
format: 2
title: North Dakota ranks 7th among US states in GDP per person and 28th in median household income
description: North Dakota's GDP per person is $102,815 and its median household income is $76,657. Hawaii is 24th in GDP per person and 5th in household income. In 19 states the two ranks differ by 10 places or more.
ogDescription: North Dakota is 7th in GDP per person ($102,815) and 28th in median household income ($76,657). Hawaii is 24th and 5th. The two ranks differ by 10 or more places in 19 states.
publishedAt: 2026-12-25
language: en
author:
  name: UD
  url: https://udus.dev
tags:
  - United States
  - GDP
  - Household income
datasets:
  - queria/bea
  - queria/us_census
sources:
  - title: Gross Domestic Product by State
    url: https://www.bea.gov/data/gdp/gdp-state
    publisher: U.S. Bureau of Economic Analysis
  - title: American Community Survey 5-Year Estimates, 2020-2024
    url: https://www.census.gov/programs-surveys/acs/data/summary-file.html
    publisher: U.S. Census Bureau
agentHint: For each state, divide 2024 current-dollar GDP (bea regional.observations, table SAGDP1, line 3) by population (table SAINC1, line 2), and list it next to median household income (us_census acs.b19013) and the share of GDP paid as compensation (SAGDP1 line 4).
socialAnnounce: |-
  We ranked US states by GDP per person and by median household income.

  North Dakota is 7th and 28th. New York is 2nd and 16th. Hawaii is 24th and 5th. The ranks differ by 10+ places in 19 states.
  Queria publishes BEA and Census Bureau data as tables you can query together.
---

North Dakota produced $102,815 of GDP per person in 2024, the 7th highest among the 50 states and the District of Columbia. Its median household income is $76,657, which ranks 28th. Nebraska is 9th in GDP per person and 29th in household income, and New York is 2nd and 16th.

Other states rank higher on household income than on GDP per person. Hawaii is 24th in GDP per person and 5th in household income. Idaho and Rhode Island each rank 20 places higher on household income than on GDP per person. In 19 of the 51 areas the two ranks differ by 10 places or more.

GDP is the 2024 current-dollar figure from the Bureau of Economic Analysis's [GDP by state](https://www.bea.gov/data/gdp/gdp-state) accounts, divided by BEA's 2024 population. Household income is the median from the Census Bureau's [American Community Survey](https://www.census.gov/programs-surveys/acs/data/summary-file.html) 5-year estimates for 2020 to 2024, in 2024 dollars. The two measure different things. GDP per person is the value produced in a state divided by everyone who lives there, and it includes company profits, taxes on production and imports, and depreciation of equipment as well as pay. Median household income is what the household in the middle of the distribution receives.

## North Dakota and Nebraska rank about 20 places lower on household income than on GDP

The chart shows, for each area, its rank in GDP per person minus its rank in median household income. A positive number means the state ranks higher on household income.

```spec title="Rank in GDP per person minus rank in median household income, 50 states and the District of Columbia"
plot:
  - mark: barX
    data: { from: rank_gaps }
    x: places_gained
    y: state
    sort: { y: data }
    fill: side
    tip: true
  - mark: ruleX
    data: [{}]
    x: 0
    stroke: "#64748b"
  - legend: color
colorDomain: [Ranks higher on household income, Ranks higher on GDP per person]
colorRange: ["#2166ac", "#b2182b"]
colorLabel: null
xLabel: Places higher (+) or lower (−) on household income than on GDP per person
yLabel: null
xGrid: true
marginLeft: 140
height: 950
```

North Dakota ranks 21 places lower on household income than on GDP per person, and Nebraska 20. Wyoming (15 places), New York and Ohio (14 each) and Delaware (12) follow. New York's GDP per person is $116,402 and its median household income is $85,974. Delaware's are $106,529 and $84,954.

At the other end, Idaho is 45th in GDP per person ($64,818) and 25th in household income ($77,800). Rhode Island is 35th and 15th, Hawaii 24th and 5th, Vermont 37th and 20th. Maryland is 16th in GDP per person and 3rd in household income, at $103,678.

The District of Columbia is first on both measures, with GDP per person of $269,820 and a median household income of $109,870. GDP is counted where the work is done and population where people live, so the output of people who commute into the District counts in its GDP while they are not in its population. The same effect may raise GDP per person in states that draw commuters and lower it in states that send them.

## A state's GDP per person is a loose guide to what its households receive

Each dot is a state. The District of Columbia is left out of the next two charts because its GDP per person is more than twice that of any state.

```spec title="GDP per person in 2024 and median household income, 50 states"
plot:
  - mark: dot
    data: { from: fifty }
    x: gdp_per_capita
    y: median_household_income
    r: 4.5
    fill: move_group
    fillOpacity: 0.8
    tip: true
  - legend: color
colorDomain: [Income rank 10+ places higher, Within 9 places, Income rank 10+ places lower]
colorRange: ["#2166ac", "#94a3b8", "#b2182b"]
colorLabel: null
xLabel: GDP per person, 2024 ($)
yLabel: Median household income, 2020-2024 ($)
xGrid: true
yGrid: true
height: 440
```

The correlation between the two is 0.72 across the 50 states, and 0.60 when the District of Columbia is included. Mississippi is last on both measures. Between the extremes, states with similar GDP per person have quite different household incomes. Nebraska ($98,530) and Connecticut ($98,559) produce almost the same GDP per person, and the median household income is $76,475 in Nebraska and $95,781 in Connecticut.

## States where less of GDP is paid as compensation have lower household income relative to GDP per person

BEA divides each state's GDP into compensation of employees, taxes on production and imports less subsidies, and gross operating surplus, which covers profits, proprietors' income and depreciation of capital. The chart plots the share of GDP paid as compensation against median household income as a percentage of GDP per person.

```spec title="Compensation as a share of GDP, and median household income as a percentage of GDP per person, 50 states"
plot:
  - mark: dot
    data: { from: fifty }
    x: compensation_pct_of_gdp
    y: income_pct_of_gdp_per_capita
    r: 4.5
    fill: move_group
    fillOpacity: 0.8
    tip: true
  - legend: color
colorDomain: [Income rank 10+ places higher, Within 9 places, Income rank 10+ places lower]
colorRange: ["#2166ac", "#94a3b8", "#b2182b"]
colorLabel: null
xLabel: Compensation of employees as % of state GDP, 2024
yLabel: Median household income as % of GDP per person
xGrid: true
yGrid: true
height: 440
```

The correlation is 0.70. Both ratios have GDP in the denominator, so part of this correlation is built in. Compensation is 39.8% of GDP in Delaware, 42.5% in Nebraska, 44.6% in South Dakota, 45.2% in North Dakota and 45.4% in Wyoming, the five lowest shares. All five rank at least 10 places lower on household income than on GDP per person. The highest share among the states is 56.4%, in Oregon.

This comparison does not show why the compensation share is low in those states, and other things separate the two measures as well. A median is not an average, and households differ in size from state to state.

```spec title="GDP per person, household income and compensation share by state"
input: table
from: states
```

## How to use this when you compare state economies

- Name the measure when you rank states. Nebraska and Connecticut are 9th and 8th on GDP per person, and 29th and 9th on household income.
- Use household income, not GDP per person, when the question is what households receive before tax. Neither figure here is adjusted for state price levels.
- Look at the compensation share of GDP before reading a high GDP per person as high pay.

## Data sources

GDP, compensation and population are from the Bureau of Economic Analysis's annual state accounts (tables SAGDP1 and SAINC1) for 2024, which BEA last updated on September 30, 2026. Median household income is table B19013 of the American Community Survey 5-year estimates for 2020 to 2024, published by the U.S. Census Bureau. Both were read from Queria on December 25, 2026. Puerto Rico is not included.

The two agencies publish these figures in different formats. Queria publishes both with the same state codes, so they join on one column. You can open the [BEA regional table](/datasets/queria/bea/regional/observations) and the [median household income table](/datasets/queria/us_census/acs/b19013) to check any figure here or to run the same comparison for counties.

```sql id=states
WITH gdp AS (
  SELECT geo_fips,
    max(value) FILTER (WHERE table_code = 'SAGDP1' AND line_code = '3') AS gdp_millions,
    max(value) FILTER (WHERE table_code = 'SAGDP1' AND line_code = '4') AS compensation_millions,
    max(value) FILTER (WHERE table_code = 'SAINC1' AND line_code = '2') AS population
  FROM bea.regional.observations
  WHERE table_code IN ('SAGDP1', 'SAINC1')
    AND frequency = 'annual'
    AND period_start = DATE '2024-01-01'
  GROUP BY geo_fips
)
SELECT
  i.area_name AS state,
  round(g.gdp_millions * 1e6 / g.population) AS gdp_per_capita,
  i.B19013_001E AS median_household_income,
  round(100.0 * g.compensation_millions / g.gdp_millions, 1) AS compensation_pct_of_gdp,
  round(100.0 * i.B19013_001E / (g.gdp_millions * 1e6 / g.population), 1) AS income_pct_of_gdp_per_capita,
  rank() OVER (ORDER BY g.gdp_millions / g.population DESC) AS gdp_rank,
  rank() OVER (ORDER BY i.B19013_001E DESC) AS income_rank,
  rank() OVER (ORDER BY g.gdp_millions / g.population DESC) - rank() OVER (ORDER BY i.B19013_001E DESC) AS places_gained
FROM us_census.acs.b19013 i
JOIN gdp g ON g.geo_fips = i.state_code || '000'
WHERE i.area_level = 'state' AND i.state_code <> '72'
ORDER BY places_gained DESC, state
```

```sql id=fifty
SELECT *,
  CASE WHEN places_gained >= 10 THEN 'Income rank 10+ places higher'
       WHEN places_gained <= -10 THEN 'Income rank 10+ places lower'
       ELSE 'Within 9 places' END AS move_group
FROM states
WHERE state <> 'District of Columbia'
```

```sql id=summary
-- Not plotted. Supports the correlations and counts in the text.
SELECT
  count(*) AS areas,
  round(corr(gdp_per_capita, median_household_income), 2) AS corr_all,
  round(corr(gdp_per_capita, median_household_income) FILTER (WHERE state <> 'District of Columbia'), 2) AS corr_50_states,
  round(corr(compensation_pct_of_gdp, income_pct_of_gdp_per_capita) FILTER (WHERE state <> 'District of Columbia'), 2) AS corr_compensation_50_states,
  count(*) FILTER (WHERE abs(places_gained) >= 10) AS moved_10_or_more,
  min(compensation_pct_of_gdp) AS lowest_compensation_pct,
  max(compensation_pct_of_gdp) FILTER (WHERE state <> 'District of Columbia') AS highest_compensation_pct_50_states
FROM states
```

```sql id=rank_gaps
SELECT state, places_gained,
  CASE WHEN places_gained >= 0 THEN 'Ranks higher on household income' ELSE 'Ranks higher on GDP per person' END AS side
FROM states
ORDER BY places_gained DESC, state
```
