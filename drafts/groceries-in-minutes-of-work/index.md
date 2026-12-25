---
format: 2
title: A pound of ground chuck takes 12.5 minutes of work to buy in 2026, up from 10.1 in 2019, while bacon takes less
description: We divided the average US price of 17 groceries, gasoline and electricity by average hourly earnings. From 2019 to 2026, hourly pay rose 37.8%. Eleven items rose faster, led by ground chuck at 71.4%, and eight take less work to buy than in 2019.
ogDescription: US hourly pay rose 37.8% from 2019 to 2026. Ground chuck rose 71.4% and now takes 12.5 minutes of work a pound, up from 10.1. Bacon, chicken legs and bananas take less work than in 2019.
publishedAt: 2026-12-25
language: en
author:
  name: UD
  url: https://udus.dev
tags:
  - United States
  - Prices
  - Wages
datasets:
  - queria/bls
sources:
  - title: Average Price Data, Consumer Price Index
    url: https://www.bls.gov/cpi/factsheets/average-prices.htm
    publisher: U.S. Bureau of Labor Statistics
  - title: Current Employment Statistics
    url: https://www.bls.gov/ces/
    publisher: U.S. Bureau of Labor Statistics
agentHint: For the US city average price of coffee and orange juice in the BLS average price data (bls time_series.observations, survey ap), divide each month's price by average hourly earnings (series CES0500000008) and list the minutes of work by year since 1980, with the number of months each year has data
socialAnnounce: |-
  We priced 17 US groceries, gasoline and electricity in minutes of work at the average hourly wage.

  Ground chuck: 10.1 minutes a pound in 2019, 12.5 in 2026. Bacon went from 14.3 to 12.4.
  Queria publishes BLS price and wage series as tables you can query together.
---

A pound of ground chuck, a common cut of ground beef, cost an average of $3.94 in US cities in 2019 and $6.75 in the first eleven months of 2026, a rise of 71.4%. Average hourly earnings rose 37.8% over the same period, from $23.51 to $32.39. At the average wage, the pound that took 10.1 minutes of work to buy in 2019 now takes 12.5.

Of 19 everyday items, 11 take more work to buy than in 2019 and 8 take less. Beef, sugar and eggs rose the most against pay. Bacon went the other way, from 14.3 minutes a pound to 12.4, and bananas, tomatoes and lemons are among the others that take less work. Compared with 1980, all 19 take fewer minutes.

Prices are the Bureau of Labor Statistics' [average price data](https://www.bls.gov/cpi/factsheets/average-prices.htm), the monthly US city average that BLS collects for the Consumer Price Index. The wage is average hourly earnings of production and nonsupervisory employees in the private sector from the [Current Employment Statistics](https://www.bls.gov/ces/) survey, before taxes. It leaves out managers and supervisors, and it is the hourly series that goes back furthest. Minutes of work is the price divided by the wage, times 60, calculated month by month and averaged over the year.

## Eleven of 19 items rose faster than pay from 2019 to 2026

The chart shows how much the minutes of work needed for each item changed between 2019 and 2026. An item whose price rose 37.8%, the same as hourly earnings, sits at zero. The 2026 figures are the average of January to November.

```spec title="Change in minutes of work needed to buy each item, 2019 to 2026"
plot:
  - mark: barX
    data: { from: change }
    x: minutes_change_pct
    y: item
    sort: { y: data }
    fill: { sql: "CASE WHEN minutes_change_pct > 0 THEN 'Takes more work' ELSE 'Takes less work' END" }
    tip: true
  - mark: ruleX
    data: [{}]
    x: 0
    stroke: "#64748b"
  - legend: color
colorDomain: [Takes more work, Takes less work]
colorRange: ["#2166ac", "#b2182b"]
colorLabel: null
xLabel: Change in minutes of work (%)
yLabel: null
xGrid: true
marginLeft: 190
height: 560
```

The three beef cuts are all near the top. Ground chuck takes 24.4% more work, round steak 22.9% and round roast 21.7%. Sugar (24.0%) and eggs (19.9%) are in the same range. Gasoline takes 10.4% more work, at 7.4 minutes a gallon against 6.7.

Whole chicken is almost unchanged at 3.8 minutes a pound, 1.4% less work than in 2019. Its price rose 35.9%, close to the rise in pay. Chicken legs take 12.6% less work and bacon 13.3% less. Lemons are the only item whose dollar price fell, from $2.13 a pound to $2.07.

```spec title="Minutes of work at average hourly earnings, by item"
input: table
from: change
```

## Eggs took 8.2 minutes a dozen in 2025 and are back to 4.3

A dozen eggs took 3.6 minutes of work in 2019, rose to 6.2 minutes in 2022 and reached 8.2 in 2025, more than in 1980 (7.4). In 2026 the figure is 4.3. The 2025 average covers eleven months. BLS published no October 2025 price for eggs and most other items, after the federal government shutdown stopped that month's survey.

```spec title="Minutes of work needed to buy five items, yearly average, 1980 to 2026"
plot:
  - mark: line
    data: { from: trend }
    x: year
    y: minutes
    stroke: item
    tip: true
  - legend: color
colorLabel: null
xLabel: null
yLabel: Minutes of work
xTickFormat: d
yGrid: true
yZero: true
height: 380
```

Ground chuck fell from 16.1 minutes a pound in 1980 to 8.3 in 2000, and has climbed since 2023, from 10.4 to 12.5. Bacon has stayed between 10.2 and 16.8 minutes over the whole period and is the item that changed least since 1980, down 3.1%. Chicken legs changed most: 9.3 minutes a pound in 1980 and 3.2 now, down 65.8%.

All figures use one national average wage. A worker paid less than $32.39 an hour needs more minutes for every item, in the same proportions, and the comparison says nothing about rent, health care or other costs that are not in the average price data.

## How to use this when you write about prices

- When a price makes news, put it next to pay. Egg prices in 2026 are 65.2% above 2019 in dollars, and 19.9% above in minutes of work.
- Check the yearly series before comparing two years. The answer for eggs depends heavily on whether the end year is 2025 or 2026.
- Count the months behind each yearly average before you quote it. Some items have months with no published price, and the `yearly` query in this article returns the number of months behind each figure.

## Data sources

Prices are the U.S. city average series of the Bureau of Labor Statistics' average price data, and earnings are series CES0500000008 of the Current Employment Statistics survey, seasonally adjusted. Both were read from Queria on December 25, 2026, with data through November 2026. BLS revises recent earnings figures, so the latest months can change.

BLS publishes prices and earnings as separate downloads with different layouts. Queria holds both in one table with one row per series and month, so a price can be divided by a wage in a single query. You can open the [BLS observations table](/datasets/queria/bls/time_series/observations) and the [list of series](/datasets/queria/bls/time_series/series) to check the figures here or to price a different item in minutes of work.

```sql id=monthly
-- Price and hourly earnings for each item and month. Electricity is priced per 10 kWh
SELECT
  CASE p.series_id
    WHEN 'APU0000701111' THEN 'Flour, 1 lb'
    WHEN 'APU0000701312' THEN 'Rice, 1 lb'
    WHEN 'APU0000702111' THEN 'White bread, 1 lb'
    WHEN 'APU0000702421' THEN 'Chocolate chip cookies, 1 lb'
    WHEN 'APU0000703111' THEN 'Ground chuck, 1 lb'
    WHEN 'APU0000703311' THEN 'Round roast, 1 lb'
    WHEN 'APU0000703511' THEN 'Round steak, 1 lb'
    WHEN 'APU0000704111' THEN 'Bacon, 1 lb'
    WHEN 'APU0000706111' THEN 'Whole chicken, 1 lb'
    WHEN 'APU0000706212' THEN 'Chicken legs, 1 lb'
    WHEN 'APU0000708111' THEN 'Eggs, 1 dozen'
    WHEN 'APU0000710411' THEN 'Ice cream, half gallon'
    WHEN 'APU0000711211' THEN 'Bananas, 1 lb'
    WHEN 'APU0000711412' THEN 'Lemons, 1 lb'
    WHEN 'APU0000712311' THEN 'Tomatoes, 1 lb'
    WHEN 'APU0000715211' THEN 'Sugar, 1 lb'
    WHEN 'APU0000718311' THEN 'Potato chips, 16 oz'
    WHEN 'APU000072610' THEN 'Electricity, 10 kWh'
    WHEN 'APU000074714' THEN 'Gasoline, 1 gallon'
  END AS item,
  p.period_start,
  CASE WHEN p.series_id = 'APU000072610' THEN p.value * 10 ELSE p.value END AS price,
  w.value AS wage,
  CASE WHEN p.series_id = 'APU000072610' THEN p.value * 10 ELSE p.value END / w.value * 60 AS minutes
FROM bls.time_series.observations p
JOIN bls.time_series.observations w ON w.period_start = p.period_start
WHERE p.survey_code = 'ap' AND p.frequency = 'monthly' AND p.value IS NOT NULL
  AND p.series_id IN ('APU0000701111', 'APU0000701312', 'APU0000702111', 'APU0000702421', 'APU0000703111', 'APU0000703311', 'APU0000703511', 'APU0000704111', 'APU0000706111', 'APU0000706212', 'APU0000708111', 'APU0000710411', 'APU0000711211', 'APU0000711412', 'APU0000712311', 'APU0000715211', 'APU0000718311', 'APU000072610', 'APU000074714')
  AND w.survey_code = 'ce' AND w.series_id = 'CES0500000008'
  AND w.frequency = 'monthly' AND w.value IS NOT NULL
  AND p.period_start BETWEEN DATE '1980-01-01' AND DATE '2026-11-01'
```

```sql id=yearly
-- Yearly averages of the monthly figures
SELECT
  item,
  year(period_start) AS year,
  avg(price) AS price,
  avg(wage) AS wage,
  avg(minutes) AS minutes,
  count(*) AS months
FROM monthly
GROUP BY item, year(period_start)
```

```sql id=change
-- Minutes of work in 1980, 2019 and 2026 (January to November) for each item
SELECT
  item,
  round(max(CASE WHEN year = 1980 THEN minutes END), 1) AS minutes_1980,
  round(max(CASE WHEN year = 2019 THEN minutes END), 1) AS minutes_2019,
  round(max(CASE WHEN year = 2026 THEN minutes END), 1) AS minutes_2026,
  round(max(CASE WHEN year = 2019 THEN price END), 2) AS price_2019,
  round(max(CASE WHEN year = 2026 THEN price END), 2) AS price_2026,
  round((max(CASE WHEN year = 2026 THEN price END) / max(CASE WHEN year = 2019 THEN price END) - 1) * 100, 1) AS price_change_pct,
  round((max(CASE WHEN year = 2026 THEN minutes END) / max(CASE WHEN year = 2019 THEN minutes END) - 1) * 100, 1) AS minutes_change_pct,
  round((max(CASE WHEN year = 2026 THEN minutes END) / max(CASE WHEN year = 1980 THEN minutes END) - 1) * 100, 1) AS minutes_change_since_1980_pct
FROM yearly
GROUP BY item
ORDER BY minutes_change_pct DESC, item
```

```sql id=wage
-- Not plotted. Average hourly earnings in the three years compared in the text
SELECT year, round(avg(wage), 2) AS wage, max(months) AS months
FROM yearly
WHERE year IN (1980, 2019, 2026)
GROUP BY year
ORDER BY year
```

```sql id=trend
SELECT item, year, round(minutes, 1) AS minutes, months
FROM yearly
WHERE item IN ('Ground chuck, 1 lb', 'Eggs, 1 dozen', 'Bacon, 1 lb', 'Chicken legs, 1 lb', 'Gasoline, 1 gallon')
ORDER BY item, year
```
