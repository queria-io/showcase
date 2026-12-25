---
format: 2
title: Austin has the highest work-from-home share of the 55 largest US metros at 26.8%, and Honolulu the lowest at 9.2%
description: Across the 55 US metros with a million or more people, a metro with 10 points more adults holding a bachelor's degree has a work-from-home share 5.5 points higher on average. Phoenix and Tampa are more than 5 points above that line, Honolulu 7.5 below.
ogDescription: 26.8% of workers in the Austin metro work from home, the most of the 55 largest US metros. Phoenix, 42nd in college graduates, is 13th in working from home.
publishedAt: 2026-12-25
language: en
author:
  name: UD
  url: https://udus.dev
tags:
  - United States
  - Remote work
  - Commuting
datasets:
  - queria/us_census
sources:
  - title: American Community Survey 5-Year Estimates, 2020-2024
    url: https://www.census.gov/programs-surveys/acs/data/summary-file.html
    publisher: U.S. Census Bureau
agentHint: For the counties of one metro area, compute the share of workers who work from home (us_census acs.b08301, column B08301_021E) and the share of adults 25 and over with a bachelor's degree or higher (acs.b15003), and list the counties by the gap between the two ranks.
socialAnnounce: |-
  We compared the share of people working from home with the share of college graduates in the 55 largest US metros.

  Austin leads at 26.8%. Phoenix is 42nd in graduates and 13th in working from home. Honolulu is last.
  Queria publishes Census Bureau data as tables you can query together.
---

In the Austin metro area, 26.8% of workers work from home, the highest share among the 55 US metro areas with at least a million people, not counting Puerto Rico. Honolulu has the lowest, 9.2%. The national share is 15.1%.

Metros with more college graduates have more people working from home. Across the 55 metros, a metro where the share of adults with a bachelor's degree is 10 points higher has, on average, a work-from-home share 5.5 points higher, and the correlation between the two shares is 0.83. Some metros sit well off that line. Phoenix ranks 42nd in the share of graduates and 13th in working from home. Honolulu ranks 25th in graduates and last in working from home.

The figures come from the Census Bureau's [American Community Survey](https://www.census.gov/programs-surveys/acs/data/summary-file.html) 5-year estimates for 2020 to 2024. The survey asks how each worker aged 16 and over usually got to work in the previous week, and "worked from home" is one of the answers (table B08301). A person who works at home two days a week and commutes three is counted as a commuter. Education is the share of people aged 25 and over with a bachelor's degree or higher (table B15003). The estimates average five years that include 2020 and 2021.

## The work-from-home share is 5.5 points higher for every 10 points of college graduates

Each dot is one of the 55 large metros. The line is the straight line that best fits them.

```spec title="Share of adults with a bachelor's degree and share of workers who work from home, 55 metros with 1 million or more people"
plot:
  - mark: line
    data: { from: trend_line }
    x: bachelors_pct
    y: expected_pct
    stroke: "#64748b"
    strokeDasharray: "6,4"
  - mark: dot
    data: { from: large }
    x: bachelors_pct
    y: work_from_home_pct
    r: 4
    fill: "#2166ac"
    fillOpacity: 0.7
    tip: true
xLabel: Adults 25 and over with a bachelor's degree or higher (%)
yLabel: Workers who work from home (%)
xGrid: true
yGrid: true
height: 440
```

Austin (26.8%), Raleigh (26.2%), San Francisco (25.8%) and Washington (25.4%) have the highest shares of workers at home, and in all four more than half of adults have a bachelor's degree. San Jose has the highest share of graduates, 55.5%, and is seventh in working from home at 23.5%. At the other end are Honolulu (9.2%), Memphis (9.9%) and Fresno (10.0%).

The same relationship holds outside the large metros. Across all 387 metro areas the correlation is 0.82. This is a comparison of metros, so it does not show that a degree leads any one worker to work from home.

## Phoenix and Tampa are more than 5 points above the line, Honolulu 7.5 below

The chart shows, for each metro, the share of workers at home minus the share the line predicts from that metro's share of graduates.

```spec title="Work-from-home share compared with the share expected from the metro's share of college graduates"
plot:
  - mark: barX
    data: { from: gaps }
    x: gap
    y: metro
    sort: { y: data }
    fill: side
    tip: true
  - mark: ruleX
    data: [{}]
    x: 0
    stroke: "#64748b"
  - legend: color
colorDomain: [Above the line, Below the line]
colorRange: ["#2166ac", "#b2182b"]
colorLabel: null
xLabel: Percentage points above (+) or below (−) the expected share
yLabel: null
xGrid: true
marginLeft: 150
height: 1000
```

In Phoenix, 20.5% of workers work from home, 5.5 points more than the 15.0% the line gives for a metro where 35.3% of adults are graduates. Tampa is 5.4 points above, and Sacramento, Charlotte and Portland are about 4 points above. Austin's 26.8% is 3.3 points above its expected share.

Honolulu is 7.5 points below the line, the largest gap in either direction. Oklahoma City (3.6 below), Grand Rapids (3.2), New York and Boston (3.1 each) follow. New York's share of workers at home is 16.7%, 31st of the 55, although it is 10th in graduates. Of the 55 metros, 44 are 3 points or less from the line.

The share of workers commuting by public transit is only weakly related to the share working from home. The correlation between the two is 0.20 across the 55 metros.

```spec title="Work from home, education and transit in the 55 large metros"
input: table
from: large
```

## How an office market analyst can use this

- Use the line as a benchmark for smaller areas. The same two tables cover counties and census tracts, so you can check whether a submarket has more or fewer people at home than its share of graduates predicts.
- Treat Phoenix, Tampa, Sacramento, Charlotte and Portland as metros where more people work at home than their share of graduates suggests, and Honolulu, Oklahoma City, Grand Rapids, New York and Boston as metros where fewer do.
- Do not read office occupancy from these shares. A worker who is at home two days a week is counted as a commuter.

## Data sources

All figures are from the American Community Survey 5-year estimates for 2020 to 2024, published by the U.S. Census Bureau: table B08301 (means of transportation to work), B15003 (educational attainment) and B01003 (total population). They were read from Queria on December 25, 2026. Metro areas are metropolitan statistical areas, and those in Puerto Rico are not included.

Queria publishes the tables with the same geography codes, from the nation down to block groups, so they join on one column. You can open the [commuting table](/datasets/queria/us_census/acs/b08301) and the [educational attainment table](/datasets/queria/us_census/acs/b15003) to check any figure here or to compare the counties and tracts of one metro.

```sql id=metros
SELECT
  w.area_name AS metro,
  p.B01003_001E AS population,
  w.B08301_001E AS workers,
  round(100.0 * w.B08301_021E / w.B08301_001E, 1) AS work_from_home_pct,
  round(100.0 * (e.B15003_022E + e.B15003_023E + e.B15003_024E + e.B15003_025E) / e.B15003_001E, 1) AS bachelors_pct,
  round(100.0 * w.B08301_010E / w.B08301_001E, 1) AS transit_pct,
  CASE WHEN p.B01003_001E >= 1000000 THEN '1 million or more people' ELSE 'Under 1 million' END AS size_group
FROM us_census.acs.b08301 w
JOIN us_census.acs.b15003 e USING (geo_id)
JOIN us_census.acs.b01003 p USING (geo_id)
WHERE w.area_level = 'metropolitan_area'
  AND w.area_name LIKE '%Metro Area'
  AND w.area_name NOT LIKE '%, PR Metro Area'
ORDER BY work_from_home_pct DESC, metro
```

```sql id=large
SELECT
  replace(metro, ' Metro Area', '') AS metro,
  population, work_from_home_pct, bachelors_pct, transit_pct,
  round(regr_intercept(work_from_home_pct, bachelors_pct) OVER ()
    + regr_slope(work_from_home_pct, bachelors_pct) OVER () * bachelors_pct, 1) AS expected_pct,
  round(work_from_home_pct
    - (regr_intercept(work_from_home_pct, bachelors_pct) OVER ()
       + regr_slope(work_from_home_pct, bachelors_pct) OVER () * bachelors_pct), 1) AS gap,
  rank() OVER (ORDER BY work_from_home_pct DESC) AS work_from_home_rank,
  rank() OVER (ORDER BY bachelors_pct DESC) AS bachelors_rank
FROM metros
WHERE population >= 1000000
ORDER BY gap DESC, metro
```

```sql id=trend_line
SELECT b AS bachelors_pct, round(intercept + slope * b, 1) AS expected_pct
FROM (
  SELECT regr_intercept(work_from_home_pct, bachelors_pct) AS intercept,
         regr_slope(work_from_home_pct, bachelors_pct) AS slope,
         min(bachelors_pct) AS lo, max(bachelors_pct) AS hi
  FROM large
), unnest([lo, hi]) AS t(b)
```

```sql id=fit
-- Not plotted. Supports the slope, correlations and counts in the text.
SELECT
  (SELECT count(*) FROM large) AS large_metros,
  (SELECT round(regr_slope(work_from_home_pct, bachelors_pct) * 10, 1) FROM large) AS points_per_10_points_large,
  (SELECT round(corr(work_from_home_pct, bachelors_pct), 2) FROM large) AS corr_large,
  (SELECT count(*) FROM metros) AS all_metros,
  (SELECT round(corr(work_from_home_pct, bachelors_pct), 2) FROM metros) AS corr_all,
  (SELECT round(corr(work_from_home_pct, transit_pct), 2) FROM large) AS corr_transit_large,
  (SELECT count(*) FROM large WHERE abs(gap) <= 3) AS within_3_points,
  (SELECT round(100.0 * B08301_021E / B08301_001E, 1) FROM us_census.acs.b08301 WHERE area_level = 'nation') AS us_work_from_home_pct
```

```sql id=gaps
-- The first city of each metro name and its states, to keep the chart labels short.
SELECT
  split_part(split_part(metro, ', ', 1), '-', 1) || ', ' || split_part(metro, ', ', 2) AS metro,
  gap,
  CASE WHEN gap >= 0 THEN 'Above the line' ELSE 'Below the line' END AS side
FROM large
ORDER BY gap DESC, metro
```
