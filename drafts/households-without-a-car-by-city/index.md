---
format: 2
title: One in five Detroit households has no car, and 4.9% of the city's workers commute by public transit
description: Of the 91 US cities with 250,000 or more people, 22 have at least 15% of households without a vehicle. In the 14 of them with below-median income, the typical transit share of commuting is 7.6%. In the other eight it is 15.6%.
ogDescription: 20.1% of Detroit households have no vehicle and 4.9% of its workers commute by transit. In Seattle the figures are 19.0% and 11.9%.
publishedAt: 2026-12-25
language: en
author:
  name: UD
  url: https://udus.dev
tags:
  - United States
  - Transportation
  - Public transit
datasets:
  - queria/us_census
sources:
  - title: American Community Survey 5-Year Estimates, 2020-2024
    url: https://www.census.gov/programs-surveys/acs/data/summary-file.html
    publisher: U.S. Census Bureau
agentHint: For the census tracts of one city, compute the share of households with no vehicle (us_census acs.b25044, columns B25044_003E and B25044_010E) and the share of workers commuting by public transit (acs.b08301, column B08301_010E), and list the tracts where the first is high and the second is low.
socialAnnounce: |-
  We compared households without a car and transit commuting in the 91 largest US cities.

  Detroit: 20.1% of households have no car, 4.9% of workers ride transit. Seattle: 19.0% and 11.9%.
  Queria publishes Census Bureau data as tables you can query together.
---

In Detroit, 20.1% of households have no car, truck or van, and 4.9% of the city's workers commute by public transit. Seattle has almost the same share of households without a vehicle, 19.0%, and 11.9% of its workers commute by transit. Nationally, 8.4% of households have no vehicle and 3.2% of workers commute by transit.

Among the 91 US cities with at least 250,000 people, 22 have 15% or more of households without a vehicle. Fourteen of the 22 have a median household income below the national median of $80,734. In those 14 the median transit share of commuting is 7.6%, and in the other eight it is 15.6%. New York, at $80,483, is in the lower-income group by a small margin.

The figures come from the Census Bureau's [American Community Survey](https://www.census.gov/programs-surveys/acs/data/summary-file.html) 5-year estimates for 2020 to 2024. Vehicle availability is counted per household (table B25044), and the commuting figures are per worker aged 16 and over (table B08301). The two shares do not have the same base: a household without a vehicle may have no workers in it, and a worker who rides transit may live in a household that owns a car. Cities are census places within their own boundaries (incorporated cities, plus Urban Honolulu), not metro areas, and Puerto Rico is not included.

## New York is the only large city where most households have no vehicle

The chart shows the 22 cities where at least 15% of households have no vehicle.

```spec title="Share of households with no vehicle, cities of 250,000 or more where the share is 15% or higher"
plot:
  - mark: barX
    data: { from: top }
    x: no_vehicle_pct
    y: city
    sort: { y: data }
    fill: income_group
    tip: true
  - legend: color
colorDomain: [Income above the US median, Income below the US median]
colorRange: ["#2166ac", "#b2182b"]
colorLabel: null
xLabel: Households with no vehicle available (%)
yLabel: null
xGrid: true
marginLeft: 220
height: 520
```

In New York, 55.3% of households have no vehicle. Jersey City (40.3%), Washington (36.0%), Newark (34.3%), Boston (33.3%) and San Francisco (30.2%) follow. At the other end of the 91 cities, eight have fewer than 5% of households without a vehicle, and the lowest share is 2.3%, in Gilbert, Arizona.

The share of households without a vehicle shows almost no linear relationship with a city's income. The correlation between the two across the 91 cities is -0.07. San Francisco, with a median household income of $140,970, and Cleveland, with $40,801, are both in the chart.

## Among cities where many households lack a vehicle, the lower-income ones have about half the transit share

Each dot is a city. New York is left out of this chart so the other cities are easier to see. Its figures are 55.3% and 44.0%.

```spec title="Households with no vehicle and workers commuting by public transit, cities of 250,000 or more, without New York"
plot:
  - mark: dot
    data: { from: without_new_york }
    x: no_vehicle_pct
    y: transit_pct
    r: 4
    fill: income_group
    fillOpacity: 0.75
    tip: true
  - legend: color
colorDomain: [Income above the US median, Income below the US median]
colorRange: ["#2166ac", "#b2182b"]
colorLabel: null
xLabel: Households with no vehicle available (%)
yLabel: Workers commuting by public transit (%)
xGrid: true
yGrid: true
height: 440
```

Across the 91 cities, the more households lack a vehicle, the more workers ride transit, with a correlation of 0.95, or 0.93 without New York. At a similar share of households without a vehicle, the lower-income cities have lower transit shares. Baltimore (26.7% of households without a vehicle) has a transit share of 10.3%, Buffalo (22.6%) has 8.1%, Cleveland (22.0%) has 6.5% and Detroit (20.1%) has 4.9%. Among cities with income above the national median, Seattle (19.0% of households without a vehicle) has a transit share of 11.9% and Oakland (16.2%) has 12.5%.

Driving alone is more common in the lower-income cities. In the 14 lower-income cities with at least 15% of households without a vehicle, the median share of workers who drive alone is 60.7%. In the eight higher-income cities it is 34.8%. In Detroit, 65.5% of workers drive alone.

These figures do not show how people in households without a vehicle get around. The survey reports the commute of workers only, and it does not cross-tabulate commuting with vehicle ownership in these tables.

```spec title="Vehicles, commuting and income in 91 cities"
input: table
from: cities
```

## How a transit planner can use this

- Compare your city with cities that have a similar share of households without a vehicle. Detroit and Seattle are one point apart on that share and seven points apart on transit commuting.
- Look at the two shares tract by tract. The same tables cover census tracts, so you can list the tracts where many households have no vehicle and few workers ride transit.
- Do not read the household share as a count of transit riders. Households without workers are in one figure and not the other.

## Data sources

All figures are from the American Community Survey 5-year estimates for 2020 to 2024, published by the U.S. Census Bureau: table B25044 (tenure by vehicles available), B08301 (means of transportation to work), B19013 (median household income) and B01003 (total population). They were read from Queria on December 25, 2026.

Queria publishes the tables with the same geography codes, so they join on one column. You can open the [vehicles available table](/datasets/queria/us_census/acs/b25044) and the [commuting table](/datasets/queria/us_census/acs/b08301) to check any figure here or to run the comparison for your own city's tracts.

```sql id=cities
SELECT
  CASE WHEN v.area_name LIKE 'Louisville%' THEN 'Louisville, Kentucky'
       WHEN v.area_name LIKE 'Nashville%' THEN 'Nashville, Tennessee'
       WHEN v.area_name LIKE 'Indianapolis%' THEN 'Indianapolis, Indiana'
       WHEN v.area_name LIKE 'Lexington%' THEN 'Lexington, Kentucky'
       ELSE regexp_replace(v.area_name, ' (city|town|CDP|municipality),', ',') END AS city,
  p.B01003_001E AS population,
  v.B25044_001E AS households,
  round(100.0 * (v.B25044_003E + v.B25044_010E) / v.B25044_001E, 1) AS no_vehicle_pct,
  round(100.0 * w.B08301_010E / w.B08301_001E, 1) AS transit_pct,
  round(100.0 * w.B08301_019E / w.B08301_001E, 1) AS walk_pct,
  round(100.0 * w.B08301_021E / w.B08301_001E, 1) AS work_from_home_pct,
  round(100.0 * w.B08301_003E / w.B08301_001E, 1) AS drive_alone_pct,
  i.B19013_001E AS median_household_income,
  CASE WHEN i.B19013_001E >= (SELECT B19013_001E FROM us_census.acs.b19013 WHERE area_level = 'nation')
       THEN 'Income above the US median' ELSE 'Income below the US median' END AS income_group
FROM us_census.acs.b25044 v
JOIN us_census.acs.b08301 w USING (geo_id)
JOIN us_census.acs.b01003 p USING (geo_id)
JOIN us_census.acs.b19013 i USING (geo_id)
WHERE v.area_level = 'place'
  AND v.state_code <> '72'
  AND p.B01003_001E >= 250000
ORDER BY no_vehicle_pct DESC, city
```

```sql id=without_new_york
SELECT * FROM cities WHERE city <> 'New York, New York'
```

```sql id=top
SELECT city, no_vehicle_pct, transit_pct, walk_pct, drive_alone_pct, median_household_income, income_group
FROM cities
WHERE no_vehicle_pct >= 15
ORDER BY no_vehicle_pct DESC, city
```

```sql id=summary
-- Not plotted. Supports the national shares, counts, medians and correlations in the text.
SELECT
  count(*) AS cities,
  (SELECT B19013_001E FROM us_census.acs.b19013 WHERE area_level = 'nation') AS us_median_household_income,
  (SELECT round(100.0 * (B25044_003E + B25044_010E) / B25044_001E, 1) FROM us_census.acs.b25044 WHERE area_level = 'nation') AS us_no_vehicle_pct,
  (SELECT round(100.0 * B08301_010E / B08301_001E, 1) FROM us_census.acs.b08301 WHERE area_level = 'nation') AS us_transit_pct,
  count(*) FILTER (WHERE no_vehicle_pct >= 15) AS no_vehicle_15_or_more,
  count(*) FILTER (WHERE no_vehicle_pct >= 15 AND income_group = 'Income below the US median') AS of_those_income_below,
  round(median(transit_pct) FILTER (WHERE no_vehicle_pct >= 15 AND income_group = 'Income below the US median'), 1) AS median_transit_income_below,
  round(median(transit_pct) FILTER (WHERE no_vehicle_pct >= 15 AND income_group = 'Income above the US median'), 1) AS median_transit_income_above,
  round(median(drive_alone_pct) FILTER (WHERE no_vehicle_pct >= 15 AND income_group = 'Income below the US median'), 1) AS median_drive_alone_income_below,
  round(median(drive_alone_pct) FILTER (WHERE no_vehicle_pct >= 15 AND income_group = 'Income above the US median'), 1) AS median_drive_alone_income_above,
  count(*) FILTER (WHERE no_vehicle_pct < 5) AS no_vehicle_under_5,
  round(corr(no_vehicle_pct, median_household_income), 2) AS corr_no_vehicle_income,
  round(corr(no_vehicle_pct, transit_pct), 2) AS corr_no_vehicle_transit,
  round(corr(no_vehicle_pct, transit_pct) FILTER (WHERE city <> 'New York, New York'), 2) AS corr_no_vehicle_transit_without_new_york
FROM cities
```
