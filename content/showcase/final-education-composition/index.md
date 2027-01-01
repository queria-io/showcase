---
format: 2
title: 日本の最終学歴の割合は高卒が37.6%で最も多く、大学・大学院卒は21.7%
description: 2020年の国勢調査で、学校を卒業した15歳以上の人の最終学歴は、高校が37.6%、大学・大学院が21.7%、短大・高専が13.8%、小学校・中学校が12.0%、不詳が14.9%です。1980年からの推移と、都道府県別の順位表・地図を載せています。
ogDescription: 2020年の国勢調査で、最終学歴は高校が37.6%で最も多く、大学・大学院は21.7%です。1980年からの推移と都道府県別の地図を載せています。
publishedAt: 2027-01-08
author:
  name: UD
  url: https://udus.dev
tags:
  - 教育
  - 学歴
  - 国勢調査
datasets:
  - queria/e_stat
  - queria/nlftp
sources:
  - title: 社会・人口統計体系（都道府県データ）
    url: https://www.e-stat.go.jp/stat-search/database?statdisp_id=0000010105
    publisher: 総務省統計局
  - title: 社会・人口統計体系 項目定義（E 教育）
    url: https://www.e-stat.go.jp/koumoku/koumoku_teigi/E
    publisher: 総務省統計局
  - title: 令和2年国勢調査
    url: https://www.stat.go.jp/data/kokusei/2020/index.html
    publisher: 総務省統計局
agentHint: education_by_prefecture_annual の最終学歴人口（E9101〜E9106）で、1980年から2020年に高校卒の割合が最も下がった都道府県と、短大・高専卒の割合が最も上がった都道府県を調べて
socialAnnounce: |-
  日本の最終学歴の割合を2020年の国勢調査で集計しました。高校が37.6%で最も多く、大学・大学院は21.7%です。1980年は小学校・中学校が42.6%で最多でした。

  都道府県別の順位表と地図も載せています。
---

2020年の国勢調査で、学校を卒業した15歳以上の人（1億76万人）の最終学歴は、高校が37.6%で最も多く、大学・大学院が21.7%、短大・高専が13.8%、小学校・中学校が12.0%です。残りの14.9%は、最終学歴を答えなかった人（不詳）です。不詳の人を除いて計算すると、高校が44.2%、大学・大学院が25.6%、短大・高専が16.2%、小学校・中学校が14.1%になります。

この記事では、最終学歴の内訳を1980年から2020年まで並べ、都道府県別の順位表と地図を載せます。

## 最終学歴の割合（2020年）

```spec
{ "input": "table", "from": "national_2020" }
```

人数では、高校が3,785万人、大学・大学院が2,190万人、短大・高専が1,389万人、小学校・中学校が1,207万人、不詳が1,506万人です。

この統計の区分は4つです。専修学校・各種学校を卒業した人は、入学の資格と修業年限に応じて、4つの区分のいずれかに入ります。在学中の人と、学校に通ったことがない人は、卒業者に含みません。

## 1980年は小学校・中学校が42.6%で最も多かった

卒業者に占める割合を、1980年から10年おきに並べました。

```spec
{
  "plot": [
    {
      "mark": "line",
      "data": { "from": "national_trend" },
      "x": "year",
      "y": "share",
      "stroke": "category",
      "tip": true
    },
    {
      "mark": "dot",
      "data": { "from": "national_trend" },
      "x": "year",
      "y": "share",
      "fill": "category",
      "tip": true
    },
    { "legend": "color" }
  ],
  "colorDomain": ["小学校・中学校", "高校", "短大・高専", "大学・大学院", "不詳"],
  "colorRange": ["#94a3b8", "#3b82f6", "#22c55e", "#ef4444", "#d4d4d8"],
  "colorLabel": null,
  "xLabel": "年",
  "xTickFormat": "d",
  "yLabel": "卒業者に占める割合（%）",
  "yGrid": true,
  "yZero": true
}
```

1980年は小学校・中学校が42.6%、高校が42.1%で、この2つで卒業者の85%を占めていました。大学・大学院は8.8%、短大・高専は6.3%です。

小学校・中学校の割合は、1990年に31.7%、2000年に24.0%、2020年に12.0%と下がりました。高校は1990年に45.5%で最も多くなり、2000年までほぼ同じ水準で、その後は2020年の37.6%まで下がっています。大学・大学院は40年で8.8%から21.7%に、短大・高専は6.3%から13.8%に上がりました。

不詳の割合は2000年まで4%未満でしたが、2010年に13.1%、2020年に14.9%になりました。2010年以降の割合を前の年と比べるときは、不詳が増えた分だけ、4つの区分の割合が小さく出ます。

## 都道府県別の高校卒の割合は、秋田県の54.6%から東京都の31.7%まで

不詳の割合は都道府県によって6.2%から26.9%まで違うので、都道府県の比較では、不詳の人を除いた割合を使います。高校卒の割合を地図にしました。色が濃いほど割合が高い都道府県です。

```spec
{
  "map": [
    {
      "mark": "geo",
      "data": { "from": "high_school_map" },
      "geometry": "geojson",
      "fill": "high_school",
      "label": "pref_name",
      "name": "高校卒の割合（%・不詳を除く）"
    }
  ],
  "longitude": 137,
  "latitude": 37.8,
  "zoom": 3.7
}
```

高校卒の割合が高いのは、秋田県（54.6%）、山形県（54.5%）、大分県（54.3%）です。低いのは、東京都（31.7%）、神奈川県（36.8%）、京都府（41.2%）です。

46道府県では高校卒が最も多い区分で、14県では半分を超えます。東京都だけは大学・大学院卒（43.2%）が高校卒を上回ります。

47都道府県の4つの区分の割合は、次の表のとおりです。

```spec
{ "input": "table", "from": "pref_table" }
```

小学校・中学校の割合が高いのは、青森県（23.7%）、岩手県（22.1%）、高知県（21.4%）で、低いのは東京都（7.6%）、神奈川県（9.3%）、広島県（11.0%）です。短大・高専は、長野県と広島県が18.5%、神奈川県が18.4%で高く、秋田県（12.1%）、青森県（12.3%）、山形県（13.0%）で低くなっています。

大学・大学院卒の割合の都道府県の差と、不詳を除くかどうかで順位が変わる県は、[大卒の割合の記事](/reports/queria/university-education-gap)にまとめています。

## この数字を読むときの注意

- 割合の分母は、学校を卒業した15歳以上の人です。若い世代だけの割合ではなく、高齢の人も含む全体の内訳です
- 不詳の人の学歴は分かりません。不詳を除いた割合は、不詳の人の学歴の内訳が、答えた人と同じだと仮定した値です
- 年齢別・男女別の2020年の内訳は、この表にありません

## データの出典

本記事は e-Stat [社会・人口統計体系](https://www.e-stat.go.jp/stat-search/database?statdisp_id=0000010105)の都道府県別の最終学歴人口（`E9101`・`E9102`・`E9103`・`E9105`・`E9106`）を2026年12月25日時点で集計しています。元の統計は国勢調査で、収録は1980年から2020年まで10年おきの5時点です。2020年の全国の卒業者数（1億76万人）と、小学校・中学校（1,207万人）、高校（3,785万人）は、国立社会保障・人口問題研究所の人口統計資料集に載っている国勢調査の値と一致します。

Queriaは、e-Statの統計を、列名・単位・文字コードを統一して公開しています。本記事で使った[都道府県別の教育テーブル](/datasets/queria/e_stat/social_demographic_statistics/education_by_prefecture_annual)から、ほかの年の都道府県別の割合を計算できます。

```sql id=national_2020
WITH p AS (SELECT item_code, TRY_CAST(value AS DOUBLE) AS v FROM e_stat.social_demographic_statistics.education_by_prefecture_annual WHERE item_code IN ('E9101', 'E9102', 'E9103', 'E9105', 'E9106') AND year = 2020 AND area_name = '全国'), t AS (SELECT MAX(CASE WHEN item_code = 'E9101' THEN v END) AS tot, SUM(CASE WHEN item_code <> 'E9101' THEN v END) AS known FROM p), c AS (SELECT CASE item_code WHEN 'E9102' THEN 4 WHEN 'E9103' THEN 1 WHEN 'E9105' THEN 3 WHEN 'E9106' THEN 2 END AS ord, CASE item_code WHEN 'E9102' THEN '小学校・中学校' WHEN 'E9103' THEN '高校' WHEN 'E9105' THEN '短大・高専' WHEN 'E9106' THEN '大学・大学院' END AS category, v FROM p WHERE item_code <> 'E9101' UNION ALL SELECT 5, '不詳', tot - known FROM t) SELECT c.category AS "最終学歴", CAST(ROUND(c.v / 1e4) AS INTEGER) AS "人数（万人）", ROUND(c.v / t.tot * 100, 1) AS "卒業者に占める割合（%）", CASE WHEN c.ord < 5 THEN ROUND(c.v / t.known * 100, 1) END AS "不詳を除いた割合（%）" FROM c, t ORDER BY c.ord
```

```sql id=national_trend
WITH p AS (SELECT year, item_code, TRY_CAST(value AS DOUBLE) AS v FROM e_stat.social_demographic_statistics.education_by_prefecture_annual WHERE item_code IN ('E9101', 'E9102', 'E9103', 'E9105', 'E9106') AND year <= 2020 AND area_name = '全国'), t AS (SELECT year, MAX(CASE WHEN item_code = 'E9101' THEN v END) AS tot, SUM(CASE WHEN item_code <> 'E9101' THEN v END) AS known FROM p GROUP BY 1), c AS (SELECT year, CASE item_code WHEN 'E9102' THEN '小学校・中学校' WHEN 'E9103' THEN '高校' WHEN 'E9105' THEN '短大・高専' WHEN 'E9106' THEN '大学・大学院' END AS category, v FROM p WHERE item_code <> 'E9101' UNION ALL SELECT year, '不詳', tot - known FROM t) SELECT c.year, c.category, ROUND(c.v / t.tot * 100, 1) AS share FROM c JOIN t ON c.year = t.year ORDER BY 1, 2
```

```sql id=high_school_map
WITH p AS (SELECT area_name, SUM(CASE WHEN item_code = 'E9103' THEN TRY_CAST(value AS DOUBLE) END) AS hs, SUM(TRY_CAST(value AS DOUBLE)) AS known FROM e_stat.social_demographic_statistics.education_by_prefecture_annual WHERE item_code IN ('E9102', 'E9103', 'E9105', 'E9106') AND year = 2020 AND area_name <> '全国' GROUP BY 1) SELECT b.prefecture AS pref_name, ST_AsGeoJSON(b.geometry) AS geojson, ROUND(p.hs / p.known * 100, 1) AS high_school FROM nlftp.boundary.prefectures b JOIN p ON b.prefecture = p.area_name
```

```sql id=pref_table
WITH p AS (SELECT area_name, MAX(CASE WHEN item_code = 'E9101' THEN TRY_CAST(value AS DOUBLE) END) AS tot, MAX(CASE WHEN item_code = 'E9102' THEN TRY_CAST(value AS DOUBLE) END) AS js, MAX(CASE WHEN item_code = 'E9103' THEN TRY_CAST(value AS DOUBLE) END) AS hs, MAX(CASE WHEN item_code = 'E9105' THEN TRY_CAST(value AS DOUBLE) END) AS jc, MAX(CASE WHEN item_code = 'E9106' THEN TRY_CAST(value AS DOUBLE) END) AS un FROM e_stat.social_demographic_statistics.education_by_prefecture_annual WHERE item_code IN ('E9101', 'E9102', 'E9103', 'E9105', 'E9106') AND year = 2020 AND area_name <> '全国' GROUP BY 1), s AS (SELECT *, js + hs + jc + un AS known FROM p) SELECT CAST(ROW_NUMBER() OVER (ORDER BY hs / known DESC, area_name) AS INTEGER) AS "高校卒の割合の順位", area_name AS "都道府県", ROUND(hs / known * 100, 1) AS "高校（%）", ROUND(un / known * 100, 1) AS "大学・大学院（%）", ROUND(jc / known * 100, 1) AS "短大・高専（%）", ROUND(js / known * 100, 1) AS "小学校・中学校（%）", ROUND((tot - known) / tot * 100, 1) AS "不詳の割合（%）" FROM s ORDER BY hs / known DESC, area_name
```
