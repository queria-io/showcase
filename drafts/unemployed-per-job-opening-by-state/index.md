---
format: 2
title: California had 1.63 unemployed people per job opening in 2025, up from 1.04 in 2019, while Mississippi went from 1.33 to 0.78
description: In 2022 no state had more unemployed people than job openings. In 2025, 17 did, led by California, Washington, Nevada and Oregon. The ratio is higher than in 2019 in 42 of the 51 areas (50 states and the District of Columbia) and lower in 9.
ogDescription: Unemployed people per job opening in 2025 were 1.63 in California and 0.78 in Mississippi. In 2019 Mississippi had the highest ratio of any state, 1.33.
publishedAt: 2026-12-25
language: en
author:
  name: UD
  url: https://udus.dev
tags:
  - United States
  - Labor market
  - Unemployment
datasets:
  - queria/bls
sources:
  - title: Job Openings and Labor Turnover Survey, state estimates
    url: https://www.bls.gov/jlt/jlt_statedata.htm
    publisher: U.S. Bureau of Labor Statistics
  - title: Local Area Unemployment Statistics
    url: https://www.bls.gov/lau/
    publisher: U.S. Bureau of Labor Statistics
agentHint: For one state, divide monthly unemployment (bls time_series.observations, survey la, series LASST plus the state FIPS code plus 0000000000004) by monthly job openings (survey jt, series JTS000000 plus the state code plus 0000000JOL, in thousands) from 2019 on, and list the months with the highest and lowest ratio.
socialAnnounce: |-
  We divided the number of unemployed people by the number of job openings in every US state, 2019 to 2025.

  California went from 1.04 to 1.63. Mississippi went from 1.33, the highest in 2019, to 0.78.
  Queria publishes Bureau of Labor Statistics data as tables you can query together.
---

California had 1.63 unemployed people for every job opening in 2025, the highest ratio of any state and up from 1.04 in 2019. Mississippi had the highest ratio in 2019, 1.33, and was at 0.78 in 2025.

In 2022 no state had more unemployed people than job openings, and the highest ratio was 0.77. In 2025, 17 of the 51 areas (the 50 states and the District of Columbia) did, led by California (1.63), Washington (1.50), Nevada (1.39) and Oregon (1.38). Compared with 2019, the ratio is higher in 42 of the 51 areas and lower in 9. BLS estimates state job openings with a model, so small differences between states may not be meaningful.

Both series come from the Bureau of Labor Statistics. Job openings are the state estimates of the [Job Openings and Labor Turnover Survey](https://www.bls.gov/jlt/jlt_statedata.htm), and the number of unemployed people is from [Local Area Unemployment Statistics](https://www.bls.gov/lau/). Both are monthly and seasonally adjusted. The ratio for a year is the sum of the monthly counts of unemployed people divided by the sum of the monthly counts of job openings. A ratio above 1 means there were more people looking for work than openings. State data run through December 2025. The table has no state unemployment value for October 2025, so the 2025 figures cover the other eleven months.

## The ratio rose most in Oregon, California, Washington and Colorado

The chart shows each state's ratio in 2019 and in 2025.

```spec title="Unemployed people per job opening in 2019 and 2025, 50 states and the District of Columbia"
plot:
  - mark: ruleY
    data: { from: compare }
    y: state
    x1: ratio_2019
    x2: ratio_2025
    stroke: "#cbd5e1"
    strokeWidth: 2
  - mark: dot
    data: { from: compare }
    y: state
    x: ratio_2019
    r: 4
    fill: { sql: "'2019'" }
    tip: true
  - mark: dot
    data: { from: compare }
    y: state
    x: ratio_2025
    r: 4
    fill: { sql: "'2025'" }
    sort: { y: "-x" }
    tip: true
  - mark: ruleX
    data: [{}]
    x: 1
    stroke: "#64748b"
    strokeDasharray: "6,4"
  - legend: color
colorDomain: ["2019", "2025"]
colorRange: ["#94a3b8", "#2166ac"]
colorLabel: null
xLabel: Unemployed people per job opening (dashed line = 1)
yLabel: null
xGrid: true
marginLeft: 140
height: 1000
```

Oregon's ratio rose by 0.62, from 0.76 to 1.38, the largest increase. California follows (up 0.59), then Washington (0.49, from 1.01 to 1.50), Colorado (0.48, from 0.56 to 1.04) and Nevada (0.43, from 0.96 to 1.39).

The largest decline is in Mississippi, down 0.55. Louisiana (down 0.19, from 1.06 to 0.87), West Virginia (0.17) and Georgia (0.16, from 0.80 to 0.64) follow. The lowest ratio in 2025 is 0.47, in South Dakota.

## In California openings fell and unemployment rose. In Mississippi it was the reverse

The ratio moves when either number moves. California averaged 766,333 job openings a month in 2019 and 665,818 in 2025, a fall of 13.1%. Its number of unemployed people rose 36.0%, from 797,202 to 1,084,395. In Mississippi, openings rose 19.5%, from 52,583 to 62,818, and the number of unemployed people fell 29.8%, from 70,125 to 49,231.

Job openings were lower in 2025 than in 2019 in 28 of the 51 areas. The table lists the change in both numbers for every state.

```spec title="Unemployed people per job opening, and change in openings and unemployment from 2019 to 2025"
input: table
from: compare
```

## Every state's ratio was highest in 2020 and lowest in 2022 or 2023

The chart follows six states year by year.

```spec title="Unemployed people per job opening, yearly, six states, 2019 to 2025"
plot:
  - mark: line
    data: { from: trend }
    x: year
    y: unemployed_per_opening
    stroke: state
    tip: true
  - mark: ruleY
    data: [{}]
    y: 1
    stroke: "#64748b"
    strokeDasharray: "6,4"
  - legend: color
colorLabel: null
xLabel: null
yLabel: Unemployed people per job opening
xTickFormat: "d"
yGrid: true
height: 420
```

All 51 areas had their highest ratio in 2020 and their lowest in 2022 or 2023. California went from 2.86 in 2020 to 0.66 in 2022 and was back above 1 in 2023. Mississippi reached 0.48 in 2023 and rose in each of the two years after, to 0.78 in 2025 against 1.33 in 2019. The median state ratio was 0.76 in 2019, 0.47 in 2022 and 0.91 in 2025.

## How a workforce agency or recruiter can use this

- Look at the ratio together with its two parts. In California both parts moved against job seekers, and in Mississippi both moved in their favor.
- Compare with 2019, not with 2022. The ratio was higher in 2025 than in 2022 in all 51 areas, and 2022 was the lowest year in most of them.
- Compute the monthly ratio for your own state from the table linked below, and keep the measure's limits in mind. An opening and an unemployed person in the same state may be in different occupations or far apart.

## Data sources

Job openings are the seasonally adjusted total nonfarm state series of the Job Openings and Labor Turnover Survey, and unemployment is the seasonally adjusted statewide series of Local Area Unemployment Statistics, both published by the Bureau of Labor Statistics. They were read from Queria on December 25, 2026, with state data through December 2025 and no state unemployment figure for October 2025. BLS revises both series.

Queria publishes all BLS series in one table with their codes, so the two surveys join on the state code and the month. You can open the [BLS observations table](/datasets/queria/bls/time_series/observations) to check any figure here or to compute the ratio for your state month by month.

```sql id=monthly
SELECT
  d.name AS state,
  j.period_start AS month,
  j.value * 1000 AS job_openings,
  u.value AS unemployed
FROM bls.time_series.observations j
JOIN bls.time_series.series_dimensions d
  ON d.survey_code = 'jt' AND d.series_id = j.series_id AND d.dimension = 'state'
JOIN bls.time_series.observations u
  ON u.survey_code = 'la'
 AND u.series_id = 'LASST' || d.code || '0000000000004'
 AND u.frequency = 'monthly'
 AND u.period_start = j.period_start
WHERE j.survey_code = 'jt'
  AND j.series_id LIKE 'JTS000000__0000000JOL'
  AND d.code <> '00'
  AND j.frequency = 'monthly'
  AND j.period_start >= DATE '2019-01-01'
  AND j.value IS NOT NULL
  AND u.value IS NOT NULL
```

```sql id=yearly
SELECT state, year(month) AS year,
  round(sum(unemployed) / sum(job_openings), 2) AS unemployed_per_opening,
  round(avg(job_openings)) AS job_openings, round(avg(unemployed)) AS unemployed, count(*) AS months
FROM monthly
GROUP BY state, year(month)
ORDER BY state, year
```

```sql id=compare
SELECT state,
  max(unemployed_per_opening) FILTER (WHERE year = 2019) AS ratio_2019,
  max(unemployed_per_opening) FILTER (WHERE year = 2022) AS ratio_2022,
  max(unemployed_per_opening) FILTER (WHERE year = 2025) AS ratio_2025,
  round(max(unemployed_per_opening) FILTER (WHERE year = 2025) - max(unemployed_per_opening) FILTER (WHERE year = 2019), 2) AS change_2019_2025,
  round(100.0 * (max(job_openings) FILTER (WHERE year = 2025) / max(job_openings) FILTER (WHERE year = 2019) - 1), 1) AS openings_change_pct,
  round(100.0 * (max(unemployed) FILTER (WHERE year = 2025) / max(unemployed) FILTER (WHERE year = 2019) - 1), 1) AS unemployed_change_pct
FROM yearly
GROUP BY state
ORDER BY change_2019_2025 DESC, state
```

```sql id=trend
SELECT state, year, unemployed_per_opening
FROM yearly
WHERE state IN ('California', 'Washington', 'Colorado', 'New York', 'Georgia', 'Mississippi')
ORDER BY state, year
```

```sql id=summary
-- Not plotted. Supports the counts and medians in the text.
SELECT
  count(*) AS areas,
  count(*) FILTER (WHERE ratio_2019 > 1) AS above_one_2019,
  count(*) FILTER (WHERE ratio_2022 > 1) AS above_one_2022,
  count(*) FILTER (WHERE ratio_2025 > 1) AS above_one_2025,
  count(*) FILTER (WHERE change_2019_2025 > 0) AS higher_in_2025,
  count(*) FILTER (WHERE change_2019_2025 < 0) AS lower_in_2025,
  count(*) FILTER (WHERE ratio_2025 > ratio_2022) AS higher_in_2025_than_2022,
  max(ratio_2022) AS highest_2022,
  median(ratio_2019) AS median_2019, median(ratio_2022) AS median_2022, median(ratio_2025) AS median_2025,
  count(*) FILTER (WHERE openings_change_pct < 0) AS fewer_openings_in_2025
FROM compare
```

```sql id=lows
-- Not plotted. Supports the years of the highest and lowest ratio.
SELECT lowest_year, highest_year, count(*) AS states
FROM (
  SELECT state, arg_min(year, unemployed_per_opening) AS lowest_year, arg_max(year, unemployed_per_opening) AS highest_year
  FROM yearly GROUP BY state
)
GROUP BY lowest_year, highest_year
ORDER BY lowest_year
```
