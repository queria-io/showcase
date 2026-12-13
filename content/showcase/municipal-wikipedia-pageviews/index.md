---
format: 2
title: 市町村の Wikipedia ページは、人口の中央値が150倍違う規模どうしでも閲覧数の中央値は7.2倍しか違わない
description: 日本語版 Wikipedia の市町村1,698件の72日間の閲覧数を人口の規模別に集計しました。人口の中央値が150倍違う規模どうしで、1日の閲覧数の中央値は35回と253.5回、差は7.2倍です。区は同じ規模の市町村より少なくなります。
publishedAt: 2026-12-14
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
  - title: 令和7年国勢調査
    url: https://www.stat.go.jp/data/kokusei/2025/index.html
    publisher: 総務省統計局
  - title: Wikidata 全国地方公共団体コード（P429）
    url: https://www.wikidata.org/wiki/Property:P429
    publisher: Wikimedia Foundation
agentHint: 都道府県ごとに、市町村のページの日別の閲覧数の中央値を人口の規模別に出して、同じ規模の中で閲覧数が多い町村を探して
socialAnnounce: |-
  日本語版 Wikipedia の市町村のページ1,698件を、72日間の閲覧数で比較しました。

  人口の中央値が150倍違う規模どうしで、1日の閲覧数の中央値は35回と253.5回、差は7.2倍です。10〜30万人の規模では、区は市町村の約3分の1でした。
  Queriaは行政のオープンデータを業務で使える形に整えて公開しています。
---

日本語版 Wikipedia の市町村のページ1,698件について、2026年10月1日から12月11日までの72日間の閲覧数を集計しました。市町村ごとに日別の閲覧数の中央値（日別の値を小さい順に並べたときの真ん中の値）を出します。人口の規模ごとに、その値の中央値をとると、人口5,000人未満の320件は1日35回、人口30万人以上の50件は253.5回です。人口の中央値は2,602人と389,224人で150倍違いますが、閲覧数の差は7.2倍です。東京23区と政令指定都市の区（194件）は別に集計しました。10〜30万人の規模では、区の閲覧数は同じ規模の市町村の約3分の1です。

広報・シティプロモーションの担当者は、自分の町の Wikipedia ページの閲覧数を、他の町と比べる材料にできます。ただし、閲覧数が多いか少ないかは、人口が近い他の町の水準が分からないと判断できません。この記事は、その水準を人口の規模別に示します。

集計の対象は、Wikidata の[全国地方公共団体コード（P429）](https://www.wikidata.org/wiki/Property:P429)で日本語版 Wikipedia の記事に結び付く市区町村です。区を持つ政令指定都市の本体は区と二重になるので除きます。閲覧数は Wikimedia が公開する[ページビューデータ](https://dumps.wikimedia.org/other/pageviews/)の人のアクセスで、bot と判定されたアクセスを含みません。転送ページ経由の閲覧は転送先のページに含まれます。日付は UTC です。人口は[令和7年国勢調査](https://www.stat.go.jp/data/kokusei/2025/index.html)（2025年10月1日）の値です。

```sql id=muni
-- 市区町村ごとの72日間の累計・日別の中央値・最大の1日・急増日の分。Wikidata の全国地方公共団体コード（6桁）の先頭5桁で人口と結合する。1つのコードに複数の記事が付くときは、名前順で先頭の記事だけを使う。区を持つ政令指定都市の本体は区と二重になるので除く。プロットはしない
WITH m AS (
  SELECT LEFT(e.value, 5) AS code, MIN(REPLACE(s.title, ' ', '_')) AS title
  FROM wikidata.items.external_ids e
  JOIN wikidata.items.sitelinks s ON s.id = e.id AND s.site = 'jawiki'
  WHERE e.property = 'P429'
  GROUP BY 1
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
  WHERE d.view_date BETWEEN '2026-10-01' AND '2026-12-11'
  GROUP BY 1, 2
),
dm AS (
  SELECT *, MEDIAN(vw) OVER (PARTITION BY code) AS med
  FROM dd
)
SELECT dm.code, c.area_name, c.area_level, CASE WHEN c.area_level = 'ward' THEN '区' ELSE '市町村' END AS kind, c.population,
  SUM(vw) AS total, COUNT(*) AS n_days, MIN(view_date) AS first_day, MAX(view_date) AS last_day,
  MAX(med) AS med_daily, MAX(vw) AS max_daily,
  SUM(CASE WHEN vw > 3 * med THEN vw - med ELSE 0 END) AS extra
FROM dm
JOIN e_stat.census.population_and_households_by_city_2025 c ON c.area_code = dm.code
WHERE c.area_level IN ('city', 'town_village', 'ward') AND c.population > 0
  AND NOT EXISTS (
    SELECT 1 FROM e_stat.census.population_and_households_by_city_2025 w
    WHERE w.parent_area = c.area_code AND w.area_level = 'ward'
  )
GROUP BY ALL
```

## 市町村は、人口の中央値が150倍違う規模どうしでも日々の閲覧数は7.2倍しか違わない

人口の規模を6つに分け、市町村と区に分けて、日別の閲覧数の中央値を集計しました。

```sql id=band_summary
-- 市町村（区以外）と区に分け、人口の規模で6つに分ける。市区町村ごとの日別の閲覧数の中央値を、区分ごとにさらに中央値にする
SELECT
  kind,
  band,
  COUNT(*) AS n,
  ROUND(MEDIAN(med_daily), 1) AS med_of_med,
  ROUND(MEDIAN(population)) AS med_pop,
  ROUND(QUANTILE_CONT(med_daily, 0.25), 1) AS q1,
  ROUND(QUANTILE_CONT(med_daily, 0.75), 1) AS q3
FROM (
  SELECT
    CASE WHEN area_level = 'ward' THEN '区' ELSE '市町村' END AS kind,
    CASE
      WHEN population < 5000 THEN '5,000人未満'
      WHEN population < 20000 THEN '5,000〜2万人'
      WHEN population < 50000 THEN '2〜5万人'
      WHEN population < 100000 THEN '5〜10万人'
      WHEN population < 300000 THEN '10〜30万人'
      ELSE '30万人以上'
    END AS band,
    med_daily,
    population
  FROM muni
)
GROUP BY kind, band
ORDER BY CASE WHEN kind = '市町村' THEN 0 ELSE 1 END, MIN(population)
```

```spec title="人口の規模別の、1日あたり閲覧数（規模別の中央値）"
{
  "plot": [
    {
      "mark": "barY",
      "data": { "from": "band_summary" },
      "fx": "band",
      "x": "kind",
      "y": "med_of_med",
      "fill": "kind",
      "tip": true
    }
  ],
  "xLabel": "市町村 / 区",
  "yLabel": "1日あたり閲覧数（規模別の中央値）",
  "fxLabel": "人口の規模",
  "yGrid": true,
  "yZero": true
}
```

市町村は、5,000人未満の320件が35回、5,000〜2万人の521件が39.5回で、人口の中央値が約4倍（2,602人と10,334人）違っても閲覧数はほとんど変わりません。2〜5万人（397件）は68.5回、5〜10万人（225件）は100回、10〜30万人（185件）は147.5回、30万人以上（50件）は253.5回です。

規模別の件数と、日別の閲覧数の中央値の分布（4分の1と4分の3の値）は次のとおりです。同じ規模の中の開きは、2〜5万人の市町村で54回から87.5回、10〜30万人で124回から185回です。

```sql id=band_table
SELECT kind AS '区分', band AS '人口の規模', n AS '件数', med_pop AS '人口の中央値', q1 AS '閲覧数の4分の1の値', med_of_med AS '閲覧数の中央値', q3 AS '閲覧数の4分の3の値' FROM band_summary
```

```spec
{
  "input": "table",
  "from": "band_table"
}
```

自分の町の日別の閲覧数の中央値を、同じ規模の行の4分の1の値と4分の3の値と比べます。その間にあれば、同じ規模の市町村の中央の半分に入っていて、大きな差はありません。4分の1の値を下回れば、同じ規模の4分の3の市町村より閲覧が少なく、4分の3の値を上回れば、同じ規模の4分の3の市町村より多いことになります。区を持つ政令指定都市の本体は集計に含めていないので、本体のページを比べられる行はありません。

## 区の閲覧数は、5〜30万人の規模では同じ規模の市町村の35%から42%

東京23区と政令指定都市の区（194件）は、同じ人口の市町村より閲覧数が少なくなります。5〜10万人の規模は区42回、市町村100回で42%、10〜30万人は区51回、市町村147.5回で35%です。2〜5万人は区が4件で46.8回（市町村68.5回の68%）、30万人以上は区20件で180.8回（市町村253.5回の71%）と、差は小さくなります。区の件数が多いのは5〜30万人の170件です。30万人以上の区は4分の1の値が92.3回、4分の3の値が213回と開きがあります。区の担当者は、市町村の行ではなく、上の表の区の行と比べます。

```spec title="市町村と区の散布図：人口と1日あたり閲覧数（日別の中央値）"
{
  "plot": [
    {
      "mark": "dot",
      "data": { "from": "muni" },
      "x": "population",
      "y": "med_daily",
      "r": 2.5,
      "fill": "kind",
      "fillOpacity": 0.5,
      "tip": true
    }
  ],
  "xScale": "log",
  "yScale": "log",
  "xLabel": "人口（人）",
  "yLabel": "1日あたり閲覧数（日別の中央値）",
  "xGrid": true,
  "yGrid": true
}
```

人口が同じ程度の点でも高さが上下に散らばっていて、人口だけでは閲覧数の水準が決まりません。同じ規模の中の分布は、上の表の4分の1の値から4分の3の値で示しています。

## 一部の日に閲覧が急増する市区町村があり、累計や平均はその日に引かれる

市区町村ごとに、その日の閲覧数が自分の日別の中央値の3倍を超えた日を急増日とします。急増日の閲覧数から中央値を引いた分を急増分とします。

```sql id=summary
-- 1,892件の累計・急増分の割合・急増分が3割/5割を超える件数・収録の日付範囲
SELECT
  COUNT(*) AS n,
  SUM(total) AS total_views,
  ROUND(100 * SUM(extra) / SUM(total), 1) AS extra_pct,
  SUM(CASE WHEN extra / total > 0.3 THEN 1 ELSE 0 END) AS over30,
  SUM(CASE WHEN extra / total > 0.5 THEN 1 ELSE 0 END) AS over50,
  SUM(CASE WHEN extra > 0 THEN 1 ELSE 0 END) AS with_spike,
  MIN(first_day) AS first_day,
  MAX(last_day) AS last_day,
  MIN(n_days) AS min_days,
  MAX(n_days) AS max_days
FROM muni
```

1,892件の累計は11,725,852回で、急増分はその6.3%です。急増分が累計の3割を超える市区町村は45件、5割を超えるのは13件です。累計が5,000回以上の市区町村のうち、急増分の割合が高い12件は次のとおりです。

```sql id=spike_top
-- 累計5,000回以上の市区町村を、急増分の割合の高い順に12件
SELECT
  area_name,
  population,
  total,
  ROUND(total / n_days) AS avg_daily,
  med_daily,
  max_daily,
  ROUND(max_daily / med_daily) AS peak_ratio,
  ROUND(100 * extra / total, 1) AS extra_pct,
  ROUND(100.0 * total / (SELECT SUM(total) FROM muni), 1) AS pct_of_all
FROM muni
WHERE total >= 5000
ORDER BY extra / total DESC, area_name
LIMIT 12
```

```spec title="累計のうち、急増分の割合（上位12件）"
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
SELECT area_name AS '市区町村', population AS '人口', total AS '72日の累計', avg_daily AS '1日平均', med_daily AS '日別の中央値', max_daily AS '最大の1日', peak_ratio AS '最大の1日は中央値の何倍か', extra_pct AS '急増分の割合（%）' FROM spike_top
```

```spec
{
  "input": "table",
  "from": "spike_table"
}
```

最も高いのは阿武町（人口2,701人）で、累計178,356回のうち98.3%が急増分です。1日平均は2,477回ですが、日別の中央値は40回で、人口5,000人未満の市町村の規模別の中央値35回に近い水準です。最大の1日は142,049回で、中央値の3,551倍でした。この1町だけで1,892件の累計の1.5%を占めます。横浜市鶴見区は最大の1日が35,741回（中央値88.5回の404倍）、大和郡山市は24,720回（中央値205.5回の120倍）です。累計や1日平均には急増日が入るため、同じ規模の市町村と比べるときは、日別の中央値を使います。

## 自分の町の日別の閲覧数を出して、同じ規模の分布と比べる

次の SQL は、1つの市町村のページについて、この記事と同じ72日間の日別の閲覧数の中央値と最大の1日を出します。`'阿武町'` を自分の町の記事名に替えて実行します。結果が0行のときは、Wikipedia の記事のタイトルを確認します。同名の自治体は、タイトルに括弧書きが付くことがあります。出た中央値を、上の表の同じ規模の4分の1の値、中央値、4分の3の値と比べます。

```sql
WITH daily AS (
  SELECT d.view_date, SUM(d.views) AS views
  FROM wikipedia.pageviews.views_by_page_daily d
  JOIN wikipedia.pageviews.pages p USING (page_id)
  WHERE p.namespace = 0 AND REPLACE(p.title, '_', ' ') = '阿武町'
    AND d.view_date BETWEEN '2026-10-01' AND '2026-12-11'
  GROUP BY 1
)
SELECT COUNT(*) AS n_days, MEDIAN(views) AS med_daily, MAX(views) AS max_daily FROM daily
```

## データの出典

日本語版 Wikipedia の閲覧数は Wikimedia が公開するページビューデータ、市区町村と記事の対応は Wikidata の全国地方公共団体コード（P429）、人口は令和7年国勢調査の市区町村別人口を、2026-12-14 時点で集計しています。閲覧数の期間は2026年10月1日から12月11日の72日間で、全1,892件で72日分そろっています。

Queria は、Wikipedia の閲覧数・Wikidata・国勢調査の列名と単位を整え、テーブルとカラムの意味をメタデータとして添えて公開しています。[Wikipedia のページ別閲覧数](/datasets/queria/wikipedia/pageviews/views_by_page_daily)と[国勢調査の市区町村別人口](/datasets/queria/e_stat/census/population_and_households_by_city_2025)を市区町村コードで結合して、自分の町と同じ規模の市区町村の分布を確認できます。

