---
format: 2
title: 市区町村の Wikipedia ページは、人口が10倍になっても日々の閲覧数が約2倍にしかならない
description: 日本語版 Wikipedia の市区町村1,912件の72日間の閲覧数を人口と比較しました。人口5,000人未満の町村は1日35回、30万人以上の市は260回で、人口の差172倍に対して閲覧数の差は7.4倍です。
publishedAt: 2026-12-13
author:
  name: UD
  url: https://udus.dev
tags:
  - Wikipedia
  - 市区町村
  - シティプロモーション
datasets:
  - queria/wikipedia as wikipedia
  - queria/wikidata as wikidata
  - queria/e_stat as e_stat
sources:
  - title: Wikimedia Analytics ページビューデータ
    url: https://dumps.wikimedia.org/other/pageviews/
    publisher: Wikimedia Foundation
  - title: 令和7年国勢調査 人口等基本集計
    url: https://www.stat.go.jp/data/kokusei/2025/index.html
    publisher: 総務省統計局
  - title: Wikidata（全国地方公共団体コード P429）
    url: https://www.wikidata.org/wiki/Property:P429
    publisher: Wikimedia Foundation
agentHint: 都道府県ごとに、市区町村のページの日別の閲覧数の中央値を人口の規模別に出して、同じ規模の中で閲覧数が多い町村を探して
socialAnnounce: |-
  日本語版 Wikipedia の市区町村のページ1,912件を、72日間の閲覧数と人口で比較しました。

  人口が172倍違っても、1日の閲覧数は7.4倍しか違いません。広報担当の方が自分の町を同じ規模の町と比べる基準になります。
  Queriaは行政のオープンデータを業務で使える形に整えて公開しています。
---

日本語版 Wikipedia の市区町村のページ1,912件について、2026年10月1日から12月11日までの72日間の閲覧数を集計すると、日々の閲覧数は人口が10倍になっても約1.9倍にしかなりません。人口5,000人未満の町村の日別の閲覧数は中央値で35回、人口30万人以上の市は260回です。人口の中央値は2,602人と448,666人で172倍違いますが、閲覧数は7.4倍の差にとどまります。もう一つの特徴は、72日間の累計の9.5%が、日々の水準を超えた一時的な急増で占められていることです。急増分が累計の3割を超える市区町村が56件あります。

集計の対象は、Wikidata の全国地方公共団体コード（P429）で日本語版 Wikipedia の記事に結び付く市区町村です。東京23区と政令指定都市の区は区の記事で数えます。閲覧数は人のアクセスで、bot と判定されたアクセスを含みません。人口は令和7年国勢調査（2025年10月1日）の値です。閲覧数の日付は UTC です。

## 人口が10倍になっても、日々の閲覧数は約1.9倍にしかならない

```sql id=muni
-- 市区町村ごとの72日間の累計・日別の中央値・最大の1日。Wikidata の全国地方公共団体コード（6桁）の先頭5桁で人口と結合する。プロットはしない
WITH m AS (
  SELECT DISTINCT LEFT(e.value, 5) AS code, REPLACE(s.title, ' ', '_') AS title
  FROM wikidata.items.external_ids e
  JOIN wikidata.items.sitelinks s ON s.id = e.id AND s.site = 'jawiki'
  WHERE e.property = 'P429'
),
pg AS (
  SELECT p.page_id, m.code
  FROM wikipedia.pageviews.pages p
  JOIN m ON REPLACE(p.title, ' ', '_') = m.title
  WHERE p.namespace = 0
),
dd AS (
  SELECT pg.code, d.view_date, SUM(d.views) AS vw
  FROM wikipedia.pageviews.views_by_page_daily d
  JOIN pg USING (page_id)
  GROUP BY 1, 2
)
SELECT dd.code, c.area_name, c.area_level, c.population,
  SUM(vw) AS total, COUNT(*) AS n_days, MEDIAN(vw) AS med_daily, MAX(vw) AS max_daily
FROM dd
JOIN e_stat.census.population_and_households_by_city_2025 c ON c.area_code = dd.code
WHERE c.area_level IN ('city', 'town_village', 'ward') AND c.population > 0
GROUP BY ALL
```

市区町村ごとに、72日間の日別の閲覧数の中央値を出しました。中央値を使うと、特定の日に急増した分が入りません。1,912件のうち、中央値が0の市区町村はありません。

人口の規模を6つに分けた中央値は次のとおりです。

```sql id=band_summary
-- 市区町村を人口の規模で6つに分け、日別の閲覧数の中央値（市区町村ごと）の中央値を出す
SELECT
  CASE
    WHEN population < 5000 THEN '1 5,000人未満'
    WHEN population < 20000 THEN '2 5,000〜2万人'
    WHEN population < 50000 THEN '3 2〜5万人'
    WHEN population < 100000 THEN '4 5〜10万人'
    WHEN population < 300000 THEN '5 10〜30万人'
    ELSE '6 30万人以上'
  END AS band,
  COUNT(*) AS n,
  ROUND(MEDIAN(med_daily), 1) AS med_of_med,
  ROUND(MEDIAN(population)) AS med_pop,
  ROUND(QUANTILE_CONT(med_daily, 0.25), 1) AS q1,
  ROUND(QUANTILE_CONT(med_daily, 0.75), 1) AS q3
FROM muni
GROUP BY 1
ORDER BY 1
```

```spec title="人口の規模別の、1日あたり閲覧数（中央値）"
{
  "plot": [
    {
      "mark": "barY",
      "data": { "from": "band_summary" },
      "x": "band",
      "y": "med_of_med",
      "fill": "#2166ac",
      "tip": true
    },
    {
      "mark": "text",
      "data": { "from": "band_summary" },
      "x": "band",
      "y": "med_of_med",
      "text": "med_of_med",
      "dy": -8
    }
  ],
  "xLabel": "人口の規模",
  "yLabel": "1日あたり閲覧数（市区町村ごとの中央値の中央値）",
  "yGrid": true,
  "yZero": true
}
```

5,000人未満の320件は35回、5,000〜2万人の521件は39.5回で、人口の中央値が約4倍違っても閲覧数はほとんど変わりません。2〜5万人（401件）は68回、5〜10万人（254件）は96.3回、10〜30万人（326件）は114回、30万人以上（90件）は260.3回です。

1,912件すべてを点で並べると、人口が増えると閲覧数も増える関係は見えますが、傾きは緩やかです。両対数の回帰では、人口が10倍になると日別の閲覧数の中央値は1.94倍で、人口で説明できるのはばらつきの45%です。

```sql id=fit
-- 日別の閲覧数の中央値と人口の、対数どうしの回帰（傾きと決定係数）
SELECT
  COUNT(*) AS n,
  ROUND(REGR_SLOPE(LN(med_daily), LN(population)), 3) AS slope,
  ROUND(POWER(10, REGR_SLOPE(LN(med_daily), LN(population))), 2) AS x10,
  ROUND(REGR_R2(LN(med_daily), LN(population)), 2) AS r2
FROM muni
WHERE med_daily > 0
```

```spec title="市区町村の人口と、1日あたり閲覧数（中央値）"
{
  "plot": [
    {
      "mark": "dot",
      "data": { "from": "muni" },
      "x": "population",
      "y": "med_daily",
      "r": 2.5,
      "fill": "#2166ac",
      "fillOpacity": 0.4,
      "tip": true
    }
  ],
  "xScale": "log",
  "yScale": "log",
  "xLabel": "人口（人）",
  "yLabel": "1日あたり閲覧数（中央値）",
  "xGrid": true,
  "yGrid": true
}
```

同じ規模の中でも差があります。2〜5万人の401件を並べると、閲覧数の中央値の4分の1は54回以下、4分の3は87.5回以下で、同じ人口帯の中で1.6倍の開きがあります。自分の町の閲覧数は、人口が近い市区町村の分布のどこにあるかで読めます。

## 72日間の閲覧数の9.5%は、日々の水準を超えた一時的な急増分

市区町村ごとに、72日間の累計から「日別の中央値 × 72日」を引いた分を、急増分としました。1,912件の累計は12,502,549回で、急増分は9.5%です。急増分が累計の3割を超える市区町村は56件、5割を超えるのは16件です。

```sql id=summary
-- 1,912件の累計・急増分の割合・急増が3割/5割を超える件数
SELECT
  COUNT(*) AS n,
  SUM(total) AS total_views,
  ROUND(100 * (1 - SUM(med_daily * 72) / SUM(total)), 1) AS extra_pct,
  SUM(CASE WHEN (total - med_daily * 72) / total > 0.3 THEN 1 ELSE 0 END) AS over30,
  SUM(CASE WHEN (total - med_daily * 72) / total > 0.5 THEN 1 ELSE 0 END) AS over50
FROM muni
```

累計が5,000回以上の市区町村のうち、急増分の割合が高い12件は次のとおりです。

```sql id=spike_top
-- 累計5,000回以上の市区町村を、急増分の割合の高い順に12件
SELECT
  area_name,
  population,
  total,
  med_daily,
  max_daily,
  ROUND(max_daily / med_daily) AS peak_ratio,
  ROUND(100 * (total - med_daily * 72) / total, 1) AS extra_pct,
  ROUND(100.0 * total / (SELECT SUM(total) FROM muni), 1) AS pct_of_all
FROM muni
WHERE total >= 5000
ORDER BY (total - med_daily * 72) / total DESC
LIMIT 12
```

```spec title="累計のうち、日々の水準を超えた急増分の割合（上位12件）"
{
  "plot": [
    {
      "mark": "barX",
      "data": { "from": "spike_top" },
      "x": "extra_pct",
      "y": "area_name",
      "sort": { "y": "data" },
      "fill": "#b2182b",
      "tip": true
    },
    {
      "mark": "text",
      "data": { "from": "spike_top" },
      "x": "extra_pct",
      "y": "area_name",
      "sort": { "y": "data" },
      "text": "extra_pct",
      "dx": 4,
      "textAnchor": "start"
    }
  ],
  "xLabel": "急増分の割合（%）",
  "yLabel": "市区町村",
  "xGrid": true,
  "xZero": true,
  "yReverse": true,
  "height": 360
}
```

```sql id=spike_table
SELECT area_name AS '市区町村', population AS '人口', total AS '72日の累計', med_daily AS '日別の中央値', max_daily AS '最大の1日', peak_ratio AS '最大の1日は中央値の何倍か', extra_pct AS '急増分の割合（%）' FROM spike_top
```

```spec
{
  "input": "table",
  "from": "spike_table"
}
```

最も高いのは阿武町（人口2,701人）で、累計178,356回のうち98.4%が急増分です。日別の中央値は40回ですが、最大の1日は142,049回で、中央値の3,551倍でした。この1町だけで1,912件の累計の1.4%を占めます。横浜市鶴見区は最大の1日が35,741回（中央値88.5回の404倍）、大和郡山市は24,720回（中央値205.5回の120倍）です。急増の原因はこのデータからは分かりません。報道や SNS での話題が考えられるため、急増した日付を前後の出来事と照らして確認する必要があります。

## 広報・シティプロモーションの担当者が使う場面

- 閲覧数を比べる相手は、人口が近い市区町村の中央値にします。5,000人未満の町村なら1日35回、2〜5万人なら68回が目安です。全国の合計や上位の市と並べると、人口の規模で差が出るため、自分の町の水準を読み違えます
- 閲覧数の推移を施策の効果として報告する前に、日別の閲覧数を見て、急増した日が1日だけか確認します。1町で72日の累計が1,912件の累計の1.4%に達した例があり、その日を含めた累計や平均は施策の効果を表しません
- 記事の編集や記載内容の更新が閲覧数に効いたかを確かめるときは、日別の中央値を施策の前後で比べると、一時的な話題の影響を除けます

## データの出典

日本語版 Wikipedia の閲覧数は Wikimedia が公開するページビューデータ（2026年10月1日〜12月11日、UTC の日別）、市区町村と記事の対応は Wikidata の全国地方公共団体コード（P429）、人口は令和7年国勢調査の市区町村別人口を、2026-12-13 時点で集計しています。

行政データの整備に時間を取られず、自分の町の閲覧数を同じ規模の市区町村と比べられるよう、Queria は Wikipedia の閲覧数・Wikidata・国勢調査を市区町村コードでそのまま結合できる形に整えて公開しています。[Wikipedia のページ別閲覧数](/datasets/queria/wikipedia/pageviews/views_by_page_daily)、[国勢調査の市区町村別人口](/datasets/queria/e_stat/census/population_and_households_by_city_2025)から、自分の町の記事の日別の閲覧数と、人口が近い市区町村の分布を確認できます。
