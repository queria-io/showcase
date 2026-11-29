---
format: 2
title: 2015〜17年より2022〜24年の婚姻件数が多い市区町村は、全国1,739のうち18だけだった
description: 2022〜24年の婚姻件数が2015〜17年より多い市区町村は、1,739のうち18でした。人口1万人未満の町では2015年から2024年に42%減っています。
publishedAt: 2026-11-29
author:
  name: UD
  url: https://udus.dev
tags:
  - 婚姻
  - 少子化
  - 人口動態
  - 自治体
datasets:
  - queria/e_stat
sources:
  - title: 人口動態調査（人口動態統計）
    url: https://www.mhlw.go.jp/toukei/list/81-1a.html
    publisher: 厚生労働省
  - title: 住民基本台帳に基づく人口、人口動態及び世帯数
    url: https://www.soumu.go.jp/main_sosiki/jichi_gyousei/daityo/jinkou_jinkoudoutai-setaisuu.html
    publisher: 総務省
agentHint: 自分の県の市町村ごとに、婚姻件数と離婚件数を2015年から2024年まで出して、人口あたりの件数でも比べて
socialAnnounce: |-
  婚姻件数を市区町村ごとに、2015〜17年と2022〜24年で比較しました。増えたのは1,739のうち18だけです。

  結婚支援の目標づくりに。
  Queriaは行政のオープンデータを整えて公開しています
---

2015〜17年の3年間と2022〜24年の3年間で婚姻件数を比べると、2022〜24年のほうが多い市区町村は、全国1,739のうち18でした。全国の合計は21.4%減り、4割以上減った市区町村が464（27%）あります。人口1万人未満の町村では、2015年から2024年にかけて婚姻件数が42%減りました。人口10万人以上の市区は20%の減少です。

この記事の婚姻件数は、厚生労働省の[人口動態調査（人口動態統計）](https://www.mhlw.go.jp/toukei/list/81-1a.html)の値で、日本人の婚姻を夫の住所地の市区町村で数えています。東京23区を含む1,739の市区町村を対象にし、政令指定都市は市の合計で数えて区は含めません。2015年から2024年の10年間に毎年の値がそろわない市町は除いています。人口の規模は、[住民基本台帳](https://www.soumu.go.jp/main_sosiki/jichi_gyousei/daityo/jinkou_jinkoudoutai-setaisuu.html)の2020年1月1日時点の日本人人口で、1万人未満・1万〜3万人・3万〜10万人・10万人以上の4つに分けます。結婚支援や少子化対策を担当する自治体の職員が、自分の自治体の位置を確かめる使い方を想定しています。

## 2020年以降の減少は、10万人以上の市区で5%、1万人未満の町で21%だった

人口動態統計の市区町村別データは、`e_stat.vital_statistics.vital_events` に、出生・死亡・婚姻・離婚の件数が1市区町村1年1行で入っています。ここでは `marriages` 列（婚姻件数、単位は組）を使います。次の図は、規模別の婚姻件数の合計を、2015年を100とした指数で表しています。

```spec title="人口規模別の婚姻件数（2015年=100）"
{
  "plot": [
    {
      "mark": "line",
      "data": {
        "from": "trend"
      },
      "x": "year",
      "y": "idx",
      "stroke": "size_class",
      "strokeWidth": 2,
      "tip": true
    },
    {
      "mark": "dot",
      "data": {
        "from": "trend"
      },
      "x": "year",
      "y": "idx",
      "fill": "size_class",
      "tip": true
    },
    {
      "legend": "color"
    }
  ],
  "colorDomain": [
    "10万人以上",
    "3万〜10万人",
    "1万〜3万人",
    "1万人未満"
  ],
  "colorRange": [
    "#2166ac",
    "#64748b",
    "#f16913",
    "#b2182b"
  ],
  "colorLabel": null,
  "xLabel": "年",
  "xTickFormat": "d",
  "yLabel": "婚姻件数（2015年=100）",
  "yGrid": true,
  "yZero": false
}
```

2015年から2019年までは、どの規模も緩やかに下がっていました。2019年の指数は、10万人以上の市区が95.8、1万人未満の町村が85.7です。2020年に差が広がり、その後も開き続けました。10万人以上の市区は2020年の84.2から2024年の79.8まで5.2%の減少にとどまりました。1万人未満の町村は73.1から57.8まで20.9%減っています。1万〜3万人の町は75.2から60.7、3万〜10万人の市は79.7から68.8です。

人口が減ったことが主な理由かどうかは、住民1,000人あたりの婚姻件数で確かめられます。

```spec title="日本人人口1,000人あたりの婚姻件数"
{
  "plot": [
    {
      "mark": "barY",
      "data": {
        "from": "rate"
      },
      "x": "year_label",
      "y": "per_1000",
      "fill": "year_label",
      "fx": "size_class",
      "tip": true
    },
    {
      "legend": "color"
    }
  ],
  "fxDomain": [
    "10万人以上",
    "3万〜10万人",
    "1万〜3万人",
    "1万人未満"
  ],
  "colorDomain": [
    "2015年",
    "2024年"
  ],
  "colorRange": [
    "#94a3b8",
    "#2166ac"
  ],
  "colorLabel": null,
  "xAxis": null,
  "xDomain": [
    "2015年",
    "2024年"
  ],
  "yLabel": "婚姻件数（組／日本人1,000人）",
  "yGrid": true
}
```

人口1,000人あたりの婚姻件数は、10万人以上の市で5.43組から4.40組、1万人未満の町で3.36組から2.30組に下がっています。1万人未満の町の日本人人口は、2015年の276万人から2024年の233万人へ15.7%減り、婚姻件数は42.2%減りました。人口の減少だけでは、婚姻件数の減少の大きさを説明できません。

## 2015〜17年より増えた市区町村は18、4割以上減った市区町村が464ある

規模別の合計では、婚姻件数の多い大きな市の動きが全体を左右します。市区町村ごとに、2015〜17年の3年間の婚姻件数と2022〜24年の3年間の婚姻件数を比べると、増減は次のように分かれます。3年分を合計するのは、年1桁から十数組の町村では1組の増減が割合に大きく響くためです。

```spec title="増減の区分ごとの市区町村の割合（2015〜17年の合計と2022〜24年の合計の比較）"
{
  "plot": [
    {
      "mark": "barX",
      "data": {
        "from": "bands"
      },
      "x": "share_pct",
      "y": "size_class",
      "fill": "band",
      "tip": true
    },
    {
      "legend": "color"
    }
  ],
  "yDomain": [
    "10万人以上",
    "3万〜10万人",
    "1万〜3万人",
    "1万人未満"
  ],
  "colorDomain": [
    "増加",
    "0〜20%減",
    "20〜40%減",
    "40%以上減"
  ],
  "colorRange": [
    "#2166ac",
    "#fdd0a2",
    "#f16913",
    "#b2182b"
  ],
  "colorLabel": null,
  "xLabel": "市区町村の割合（%）",
  "yLabel": null,
  "marginLeft": 90
}
```

人口1万人未満の町村は520のうち242（46.5%）で、2022〜24年の婚姻件数が2015〜17年の6割以下でした。10万人以上の市区280のうち、4割以上減ったのは1市だけです。増えたのは3区、0〜20%減が102市区、20〜40%減が174市区です。

増えた18市区町村のうち14は、1万人未満の町村です。この規模の町村は、2015〜17年の婚姻件数が年平均17.1組しかなく、数組の違いで増減が入れ替わります。婚姻件数が多い自治体で増えたのは、次の4区だけでした。

```spec title="2015〜17年の婚姻件数が300組以上で、2022〜24年のほうが多い自治体"
{"input": "table", "from": "risers"}
```

## 東北の5県は3割以上減り、東京都は13.5%の減少にとどまった

次の地図は、2015〜17年の3年間の合計に対する2022〜24年の3年間の合計の増減率を、市区町村ごとに色分けしています。政令指定都市は区ごとに色を付けています。2024年に区が再編された浜松市は、区別の婚姻件数が2015年から続かないため、地図には出ません。色は−80%から+40%の範囲に丸めてあり、赤いほど減少が大きく、青いほど増えています。ホバーに出る値は丸める前の増減率です。

```spec title="市区町村別の婚姻件数の増減率（2015〜17年の合計から2022〜24年の合計へ）"
{
  "map": [
    {
      "mark": "area",
      "data": {
        "from": "map_data"
      },
      "area": "city",
      "code": "lg_code",
      "fill": "change_clipped",
      "label": "area_name",
      "name": "増減率（%）",
      "ends": [
        "減少",
        "増加"
      ]
    }
  ]
}
```

都道府県の合計で見ると、減少率が大きいのは青森県、福島県、秋田県、岩手県、山形県の順で、東北の5県が上位を占めます。減少率が小さいのは、埼玉県、神奈川県、大阪府、東京都の4都府県で、東京都が最も小さくなっています。

```spec title="都道府県の合計で、婚姻件数の減少率が大きい5県と小さい4都府県"
{"input": "table", "from": "pref_ends"}
```

## 自治体の目標づくりに使うには

結婚支援や少子化対策の担当者が、自分の自治体の婚姻件数の目標や評価の基準を決めるときは、全国平均より、同じ人口規模の自治体の推移と比べるほうが実態に近くなります。1万人未満の町村では46.5%が4割以上減っており、全国の減少率（21.4%）では小さな町の実態を測れません。

- 自分の自治体の婚姻件数を、同じ規模の区分の推移（最初の図）と並べます。2020年以降に同規模の指数より下がっているなら、その自治体に固有の要因があると考えられます
- 自分の県内の市区町村について、上の地図と同じ集計を `WHERE` 句で県コードに絞って出し、増減率の高い自治体と低い自治体を比べます
- 年に1桁から十数組の町村は、単年ではなく3年分の合計で比べます

## データの出典

本記事は e-Stat の [人口動態調査（人口動態統計）](https://www.mhlw.go.jp/toukei/list/81-1a.html) の市区町村別の婚姻件数と、[住民基本台帳に基づく人口、人口動態及び世帯数](https://www.soumu.go.jp/main_sosiki/jichi_gyousei/daityo/jinkou_jinkoudoutai-setaisuu.html) の日本人人口を、2026-11-29 時点で集計しています。婚姻件数は2015年から2024年、人口は2015年・2020年・2024年の各1月1日時点の値です。

人口動態統計と住民基本台帳の市区町村別データは、列名・単位・コードを揃えてQueriaが公開しています。記事で使った[人口動態統計のテーブル](/datasets/queria/e_stat/vital_statistics/vital_events)と[住民基本台帳の人口のテーブル](/datasets/queria/e_stat/resident_registry/population)から、自分の自治体と同じ規模の自治体の婚姻件数の推移を確かめられます。データを集めて加工する手間をかけずに、結婚支援の施策の目標を同規模の自治体と比べて決められます。

```sql id=trend
-- 人口規模別の婚姻件数。2020年1月1日の日本人人口で4区分に分ける
WITH pop AS (
  SELECT area_code, SUM(population_total) AS p
  FROM e_stat.resident_registry.population
  WHERE year = 2020 AND area_level = 'municipality' AND resident_kind = 'japanese'
  GROUP BY area_code
), complete AS (
  SELECT area_code FROM e_stat.vital_statistics.vital_events
  WHERE area_kind IN ('municipality', 'designated_city') AND year BETWEEN 2015 AND 2024
  GROUP BY area_code HAVING COUNT(DISTINCT year) = 10
), v AS (
  SELECT e.year, e.area_code, e.area_name, e.marriages,
    CASE WHEN p < 10000 THEN '1万人未満' WHEN p < 30000 THEN '1万〜3万人' WHEN p < 100000 THEN '3万〜10万人' ELSE '10万人以上' END AS size_class
  FROM e_stat.vital_statistics.vital_events e
  JOIN pop ON pop.area_code = e.area_code
  JOIN complete c ON c.area_code = e.area_code
  WHERE e.area_kind IN ('municipality', 'designated_city') AND e.year BETWEEN 2015 AND 2024
)
, s AS (SELECT size_class, year, SUM(marriages) AS marriages, COUNT(DISTINCT area_code) AS n FROM v GROUP BY size_class, year)
SELECT size_class, year, n, marriages,
  ROUND(100.0 * marriages / FIRST_VALUE(marriages) OVER (PARTITION BY size_class ORDER BY year), 1) AS idx
FROM s ORDER BY size_class, year
```

```sql id=rate
-- 日本人人口1,000人あたりの婚姻件数（2015年と2024年。人口は各年1月1日）
SELECT size_class, year, year || '年' AS year_label, marriages, japanese_population, per_1000 FROM (
WITH complete AS (
  SELECT area_code FROM e_stat.vital_statistics.vital_events
  WHERE area_kind IN ('municipality', 'designated_city') AND year BETWEEN 2015 AND 2024
  GROUP BY area_code HAVING COUNT(DISTINCT year) = 10
), cls AS (
  SELECT area_code,
    CASE WHEN SUM(population_total) < 10000 THEN '1万人未満' WHEN SUM(population_total) < 30000 THEN '1万〜3万人' WHEN SUM(population_total) < 100000 THEN '3万〜10万人' ELSE '10万人以上' END AS size_class
  FROM e_stat.resident_registry.population
  WHERE year = 2020 AND area_level = 'municipality' AND resident_kind = 'japanese'
  GROUP BY area_code
), pop AS (
  SELECT year, area_code, SUM(population_total) AS p
  FROM e_stat.resident_registry.population
  WHERE year IN (2015, 2024) AND area_level = 'municipality' AND resident_kind = 'japanese'
  GROUP BY year, area_code
)
SELECT cls.size_class, e.year,
  SUM(e.marriages) AS marriages, SUM(pop.p) AS japanese_population,
  ROUND(1000.0 * SUM(e.marriages) / SUM(pop.p), 2) AS per_1000
FROM e_stat.vital_statistics.vital_events e
JOIN complete ON complete.area_code = e.area_code
JOIN cls ON cls.area_code = e.area_code
JOIN pop ON pop.area_code = e.area_code AND pop.year = e.year
WHERE e.area_kind IN ('municipality', 'designated_city') AND e.year IN (2015, 2024)
GROUP BY cls.size_class, e.year
)
```

```sql id=bands
-- 増減の区分ごとの市区町村数。2015〜17年の合計と2022〜24年の合計を比べる
WITH pop AS (
  SELECT area_code, SUM(population_total) AS p
  FROM e_stat.resident_registry.population
  WHERE year = 2020 AND area_level = 'municipality' AND resident_kind = 'japanese'
  GROUP BY area_code
), complete AS (
  SELECT area_code FROM e_stat.vital_statistics.vital_events
  WHERE area_kind IN ('municipality', 'designated_city') AND year BETWEEN 2015 AND 2024
  GROUP BY area_code HAVING COUNT(DISTINCT year) = 10
), v AS (
  SELECT e.year, e.area_code, e.area_name, e.marriages,
    CASE WHEN p < 10000 THEN '1万人未満' WHEN p < 30000 THEN '1万〜3万人' WHEN p < 100000 THEN '3万〜10万人' ELSE '10万人以上' END AS size_class
  FROM e_stat.vital_statistics.vital_events e
  JOIN pop ON pop.area_code = e.area_code
  JOIN complete c ON c.area_code = e.area_code
  WHERE e.area_kind IN ('municipality', 'designated_city') AND e.year BETWEEN 2015 AND 2024
), c AS (
  SELECT area_code, MAX(area_name) AS area_name, MAX(size_class) AS size_class,
    SUM(CASE WHEN year BETWEEN 2015 AND 2017 THEN marriages END) AS early,
    SUM(CASE WHEN year BETWEEN 2022 AND 2024 THEN marriages END) AS late
  FROM v GROUP BY area_code
)
SELECT size_class,
  CASE WHEN late > early THEN '増加'
       WHEN late > early * 0.8 THEN '0〜20%減'
       WHEN late > early * 0.6 THEN '20〜40%減'
       ELSE '40%以上減' END AS band,
  COUNT(*) AS n,
  ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (PARTITION BY size_class), 1) AS share_pct
FROM c WHERE early > 0
GROUP BY 1, 2 ORDER BY 1, MIN(CASE WHEN late > early THEN 1 WHEN late > early * 0.8 THEN 2 WHEN late > early * 0.6 THEN 3 ELSE 4 END)
```

```sql id=totals
WITH pop AS (
  SELECT area_code, SUM(population_total) AS p
  FROM e_stat.resident_registry.population
  WHERE year = 2020 AND area_level = 'municipality' AND resident_kind = 'japanese'
  GROUP BY area_code
), complete AS (
  SELECT area_code FROM e_stat.vital_statistics.vital_events
  WHERE area_kind IN ('municipality', 'designated_city') AND year BETWEEN 2015 AND 2024
  GROUP BY area_code HAVING COUNT(DISTINCT year) = 10
), v AS (
  SELECT e.year, e.area_code, e.area_name, e.marriages,
    CASE WHEN p < 10000 THEN '1万人未満' WHEN p < 30000 THEN '1万〜3万人' WHEN p < 100000 THEN '3万〜10万人' ELSE '10万人以上' END AS size_class
  FROM e_stat.vital_statistics.vital_events e
  JOIN pop ON pop.area_code = e.area_code
  JOIN complete c ON c.area_code = e.area_code
  WHERE e.area_kind IN ('municipality', 'designated_city') AND e.year BETWEEN 2015 AND 2024
), c AS (
  SELECT area_code, MAX(area_name) AS area_name, MAX(size_class) AS size_class,
    SUM(CASE WHEN year BETWEEN 2015 AND 2017 THEN marriages END) AS early,
    SUM(CASE WHEN year BETWEEN 2022 AND 2024 THEN marriages END) AS late
  FROM v GROUP BY area_code
)
-- プロットはしない。本文の件数と割合の裏付け
SELECT COUNT(*) AS municipalities,
  SUM(CASE WHEN late > early THEN 1 END) AS increased,
  SUM(CASE WHEN late <= early * 0.6 THEN 1 END) AS down_40_or_more,
  ROUND(100.0 * SUM(CASE WHEN late <= early * 0.6 THEN 1 END) / COUNT(*), 1) AS down_40_share_pct,
  ROUND(MEDIAN(100.0 * (late - early) / early), 1) AS median_change_pct,
  SUM(early) AS marriages_2015_17, SUM(late) AS marriages_2022_24,
  ROUND(100.0 * (SUM(late) - SUM(early)) / SUM(early), 1) AS total_change_pct
FROM c WHERE early > 0
```

```sql id=small
WITH pop AS (
  SELECT area_code, SUM(population_total) AS p
  FROM e_stat.resident_registry.population
  WHERE year = 2020 AND area_level = 'municipality' AND resident_kind = 'japanese'
  GROUP BY area_code
), complete AS (
  SELECT area_code FROM e_stat.vital_statistics.vital_events
  WHERE area_kind IN ('municipality', 'designated_city') AND year BETWEEN 2015 AND 2024
  GROUP BY area_code HAVING COUNT(DISTINCT year) = 10
), v AS (
  SELECT e.year, e.area_code, e.area_name, e.marriages,
    CASE WHEN p < 10000 THEN '1万人未満' WHEN p < 30000 THEN '1万〜3万人' WHEN p < 100000 THEN '3万〜10万人' ELSE '10万人以上' END AS size_class
  FROM e_stat.vital_statistics.vital_events e
  JOIN pop ON pop.area_code = e.area_code
  JOIN complete c ON c.area_code = e.area_code
  WHERE e.area_kind IN ('municipality', 'designated_city') AND e.year BETWEEN 2015 AND 2024
), c AS (
  SELECT area_code, MAX(area_name) AS area_name, MAX(size_class) AS size_class,
    SUM(CASE WHEN year BETWEEN 2015 AND 2017 THEN marriages END) AS early,
    SUM(CASE WHEN year BETWEEN 2022 AND 2024 THEN marriages END) AS late
  FROM v GROUP BY area_code
)
-- プロットはしない。規模ごとの自治体数・2015〜17年の年平均婚姻件数・増えた自治体数
SELECT size_class, COUNT(*) AS municipalities, ROUND(AVG(early) / 3, 1) AS avg_marriages_per_year_2015_17,
  SUM(CASE WHEN late > early THEN 1 END) AS increased
FROM c WHERE early > 0 GROUP BY size_class ORDER BY size_class
```

```sql id=risers
WITH pop AS (
  SELECT area_code, SUM(population_total) AS p
  FROM e_stat.resident_registry.population
  WHERE year = 2020 AND area_level = 'municipality' AND resident_kind = 'japanese'
  GROUP BY area_code
), complete AS (
  SELECT area_code FROM e_stat.vital_statistics.vital_events
  WHERE area_kind IN ('municipality', 'designated_city') AND year BETWEEN 2015 AND 2024
  GROUP BY area_code HAVING COUNT(DISTINCT year) = 10
), v AS (
  SELECT e.year, e.area_code, e.area_name, e.marriages,
    CASE WHEN p < 10000 THEN '1万人未満' WHEN p < 30000 THEN '1万〜3万人' WHEN p < 100000 THEN '3万〜10万人' ELSE '10万人以上' END AS size_class
  FROM e_stat.vital_statistics.vital_events e
  JOIN pop ON pop.area_code = e.area_code
  JOIN complete c ON c.area_code = e.area_code
  WHERE e.area_kind IN ('municipality', 'designated_city') AND e.year BETWEEN 2015 AND 2024
), c AS (
  SELECT area_code, MAX(area_name) AS area_name, MAX(size_class) AS size_class,
    SUM(CASE WHEN year BETWEEN 2015 AND 2017 THEN marriages END) AS early,
    SUM(CASE WHEN year BETWEEN 2022 AND 2024 THEN marriages END) AS late
  FROM v GROUP BY area_code
)
-- 2015〜17年の婚姻件数が300組以上の自治体のうち、2022〜24年のほうが多いもの
SELECT area_name AS 自治体, early AS "2015〜17年の合計", late AS "2022〜24年の合計",
  ROUND(100.0 * (late - early) / early, 1) AS "増減率（%）"
FROM c WHERE early >= 300 AND late > early ORDER BY 4 DESC
```

```sql id=map_data
-- 市区町村別の増減率。政令指定都市は区ごと。浜松市は2024年に区が再編されたため含まない。
-- 色は -80% から +40% に丸めた値（change_clipped）
WITH complete AS (
  SELECT area_code FROM e_stat.vital_statistics.vital_events
  WHERE area_kind IN ('municipality', 'ward') AND year BETWEEN 2015 AND 2024
  GROUP BY area_code HAVING COUNT(DISTINCT year) = 10
), c AS (
  SELECT e.area_code, MAX(e.area_name) AS area_name,
    SUM(CASE WHEN e.year BETWEEN 2015 AND 2017 THEN e.marriages END) AS early,
    SUM(CASE WHEN e.year BETWEEN 2022 AND 2024 THEN e.marriages END) AS late
  FROM e_stat.vital_statistics.vital_events e
  JOIN complete ON complete.area_code = e.area_code
  WHERE e.area_kind IN ('municipality', 'ward') AND e.year BETWEEN 2015 AND 2024
  GROUP BY e.area_code
)
SELECT area_code AS lg_code, area_name, early, late,
  ROUND(100.0 * (late - early) / early, 1) AS change_pct,
  GREATEST(-80, LEAST(40, ROUND(100.0 * (late - early) / early, 1))) AS change_clipped
FROM c WHERE early > 0
```

```sql id=pref_ends
-- 都道府県の合計で、減少率が大きい5県と小さい4都府県
WITH p AS (
  SELECT area_name,
    SUM(CASE WHEN year BETWEEN 2015 AND 2017 THEN marriages END) AS early,
    SUM(CASE WHEN year BETWEEN 2022 AND 2024 THEN marriages END) AS late
  FROM e_stat.vital_statistics.vital_events
  WHERE area_kind = 'prefecture' GROUP BY area_name
), r AS (
  SELECT area_name, early, late, ROUND(100.0 * (late - early) / early, 1) AS change_pct,
    ROW_NUMBER() OVER (ORDER BY (late - early) * 1.0 / early, area_name) AS rn
  FROM p
)
SELECT area_name AS 都道府県, early AS "2015〜17年の合計", late AS "2022〜24年の合計", change_pct AS "増減率（%）"
FROM r WHERE rn <= 5 OR rn > 43 ORDER BY rn
```
