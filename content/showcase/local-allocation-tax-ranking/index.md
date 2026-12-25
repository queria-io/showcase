---
format: 2
title: 地方交付税が最も多い都道府県は北海道の6,562億円で、住民1人あたりでは島根県の29.4万円が1位
description: 2022年度の決算で、地方交付税を最も多く受け取った都道府県は北海道の6,562億円です。住民1人あたりでは島根県の29.4万円が最も多く、東京都は0円です。47都道府県の順位表と地図を載せています。
ogDescription: 2022年度の地方交付税は北海道の6,562億円が最も多く、住民1人あたりでは島根県の29.4万円が1位、東京都は0円です。
publishedAt: 2026-12-25
author:
  name: UD
  url: https://udus.dev
tags:
  - 地方財政
  - 地方交付税
  - 地域格差
datasets:
  - queria/e_stat
  - queria/nlftp
sources:
  - title: 統計でみる都道府県・市区町村のすがた（社会・人口統計体系）
    url: https://www.stat.go.jp/data/ssds/
    publisher: 総務省統計局
  - title: 令和4年度都道府県普通会計決算の概要
    url: https://www.soumu.go.jp/menu_news/s-news/01zaisei07_02000386.html
    publisher: 総務省
  - title: 社会・人口統計体系 項目定義（D 行政基盤）
    url: https://www.e-stat.go.jp/koumoku/koumoku_teigi/D
    publisher: 総務省統計局
agentHint: 地方交付税（D310103）と地方税（D310101）を都道府県別・年度別に取り、住民1人あたりの額の順位が2000年度からどう変わったかを見て
socialAnnounce: |-
  地方交付税を最も多く受け取っている都道府県を、2022年度の決算で調べました。総額は北海道の6,562億円、住民1人あたりでは島根県の29.4万円が1位で、東京都は0円です。

  47都道府県の順位表と地図を載せています。
---

2022年度の決算で、地方交付税を最も多く受け取った都道府県は北海道で、6,562億円です。2位は兵庫県の3,504億円、3位は大阪府の3,121億円です。住民1人あたりでは島根県の29.4万円が最も多く、高知県の27.5万円、鳥取県の27.4万円が続きます。東京都は地方交付税を受け取っておらず、0円です。

地方交付税は、自治体の税収の差を埋めるために国が配るお金です。標準的な行政に必要な額を税収でまかなえない自治体に、足りない分が配られます。この記事の額は、都道府県が受け取った分です。県内の市町村が受け取った分は含めず、最後の節で別に扱います。

## 地方交付税の都道府県ランキング（2022年度）

```spec
{ "input": "table", "from": "rank_table" }
```

総額の上位は、北海道、兵庫県、大阪府、福岡県、鹿児島県です。人口が多い府県と面積が広い道県が入ります。47都道府県の合計は9.53兆円で、北海道が6.9%を占めます。

受け取った額が少ないのは、東京都（0円）、香川県（1,297億円）、愛知県（1,331億円）、滋賀県（1,395億円）、福井県（1,407億円）、神奈川県（1,412億円）の順です。香川県・滋賀県・福井県は人口が少ない県で、愛知県と神奈川県は税収が多い県です。

## 住民1人あたりでは島根県が29.4万円で、神奈川県の19倍

総額は人口が多い府県ほど大きくなるので、住民1人あたりの額を地図にしました。色が濃いほど額が大きい都道府県です。

```spec
{
  "map": [
    {
      "mark": "geo",
      "data": { "from": "per_capita_map" },
      "geometry": "geojson",
      "fill": "per_capita",
      "label": "pref_name",
      "name": "住民1人あたりの地方交付税（万円）"
    }
  ],
  "longitude": 137,
  "latitude": 36.5,
  "zoom": 4
}
```

1人あたり20万円を超えるのは、島根県、高知県、鳥取県、徳島県、秋田県、和歌山県の6県です。5万円に届かないのは、東京都、神奈川県（1.5万円）、愛知県（1.8万円）、埼玉県（3.4万円）、千葉県（3.4万円）、大阪府（3.6万円）の6都府県です。全国の平均は7.6万円です。

総額3位の大阪府は、1人あたりでは少ないほうから6番目です。総額1位の北海道は1人あたり12.8万円で、多いほうから25番目です。

```spec
{
  "plot": [
    {
      "mark": "barX",
      "data": { "from": "per_capita_bar" },
      "x": "per_capita",
      "y": "area_name",
      "sort": { "y": "data" },
      "fill": "#3b82f6",
      "tip": true
    }
  ],
  "xLabel": "住民1人あたりの地方交付税（万円）",
  "xGrid": true,
  "xZero": true,
  "yLabel": "都道府県",
  "yReverse": true,
  "height": 980
}
```

## 高知県と鳥取県は、歳入の3分の1超が地方交付税

都道府県の歳入に占める地方交付税の割合は、高知県が37.4%で最も高く、鳥取県が36.8%、島根県が32.2%、秋田県が31.4%です。47都道府県の合計では15.0%です。

地方交付税が地方税（都道府県が自分で集める税）より多い県は18あります。高知県は地方交付税が1,858億円、地方税が900億円で、地方交付税が地方税の約2.1倍です。愛知県は地方交付税が1,331億円、地方税が1兆3,890億円です。

## 市町村が受け取る分を合わせても、1人あたりの1位は島根県

地方交付税は市町村にも配られます。2022年度に全国の市町村が受け取った額は9.10兆円で、都道府県の9.53兆円とほぼ同じです。

都道府県の分と、その都道府県にある市町村の分を合わせた額は、北海道が1兆5,643億円で最も多くなります。住民1人あたりでは島根県が52.4万円、高知県が48.9万円、鳥取県が45.5万円で、上位3県は都道府県の分だけで比べたときと同じです。東京都は、都としては0円ですが、都内の市町村が821億円を受け取っていて、1人あたり0.6万円です。

## この数字を読むときの注意

- 額は2022年度の普通会計の決算です。普通交付税と特別交付税の合計で、東日本大震災の被災県では震災復興特別交付税も含みます
- 1人あたりの額は、2022年10月1日時点の総人口で割っています
- 地方交付税の額は、税収と、標準的な行政に必要な額の計算で毎年度変わります

## データの出典

本記事は e-Stat [社会・人口統計体系](https://www.e-stat.go.jp/regional-statistics/ssdsview/prefectures)の都道府県別の地方交付税（`D310103`、市町村の分は `D320108`）、地方税（`D310101`）、歳入決算総額（`D3101`）、総人口（`A1101`）を2026年12月25日時点で集計しています。元の統計は総務省の地方財政状況調査です。北海道の6,562億円は、総務省の「令和4年度 決算状況（都道府県）」の地方交付税の額（656,171,677千円）と一致します。

住民の所得と自治体の歳入の関係は[住民の所得が高い県ほど、自治体が使えるお金は少ない](/reports/queria/regional-economy)に、財政力指数との関係は[財政力の上位10府県の記事](/reports/queria/pref-fiscal-strength-gap)にまとめています。

Queriaは、e-Statの統計を、列名・単位・文字コードを統一して公開しています。本記事で使った[都道府県別の行政基盤テーブル](/datasets/queria/e_stat/social_demographic_statistics/administrative_base_by_prefecture_annual)から、ほかの年度の順位を計算できます。

```sql id=rank_table
WITH d AS (SELECT area_name, item_code, TRY_CAST(value AS DOUBLE) AS v FROM e_stat.social_demographic_statistics.administrative_base_by_prefecture_annual WHERE item_code IN ('D310103', 'D310101', 'D3101') AND year = 2022 AND area_name <> '全国'), p AS (SELECT area_name, TRY_CAST(value AS DOUBLE) AS pop FROM e_stat.social_demographic_statistics.population_and_households_by_prefecture_annual WHERE item_code = 'A1101' AND year = 2022), w AS (SELECT area_name, MAX(CASE WHEN item_code = 'D310103' THEN v END) AS k, MAX(CASE WHEN item_code = 'D310101' THEN v END) AS tax, MAX(CASE WHEN item_code = 'D3101' THEN v END) AS rev FROM d GROUP BY 1) SELECT CAST(ROW_NUMBER() OVER (ORDER BY w.k DESC, w.area_name) AS INTEGER) AS "順位", w.area_name AS "都道府県", CAST(ROUND(w.k / 1e5) AS INTEGER) AS "地方交付税（億円）", ROUND(w.k / p.pop / 10, 1) AS "住民1人あたり（万円）", CAST(ROW_NUMBER() OVER (ORDER BY w.k / p.pop DESC, w.area_name) AS INTEGER) AS "1人あたりの順位", ROUND(w.k / w.rev * 100, 1) AS "歳入に占める割合（%）", CAST(ROUND(w.tax / 1e5) AS INTEGER) AS "地方税（億円）" FROM w JOIN p ON w.area_name = p.area_name ORDER BY w.k DESC, w.area_name
```

```sql id=per_capita_map
WITH d AS (SELECT area_name, TRY_CAST(value AS DOUBLE) AS k FROM e_stat.social_demographic_statistics.administrative_base_by_prefecture_annual WHERE item_code = 'D310103' AND year = 2022 AND area_name <> '全国'), p AS (SELECT area_name, TRY_CAST(value AS DOUBLE) AS pop FROM e_stat.social_demographic_statistics.population_and_households_by_prefecture_annual WHERE item_code = 'A1101' AND year = 2022) SELECT b.prefecture AS pref_name, ST_AsGeoJSON(b.geometry) AS geojson, ROUND(d.k / p.pop / 10, 1) AS per_capita FROM nlftp.boundary.prefectures b JOIN d ON b.prefecture = d.area_name JOIN p ON d.area_name = p.area_name
```

```sql id=per_capita_bar
WITH d AS (SELECT area_name, TRY_CAST(value AS DOUBLE) AS k FROM e_stat.social_demographic_statistics.administrative_base_by_prefecture_annual WHERE item_code = 'D310103' AND year = 2022 AND area_name <> '全国'), p AS (SELECT area_name, TRY_CAST(value AS DOUBLE) AS pop FROM e_stat.social_demographic_statistics.population_and_households_by_prefecture_annual WHERE item_code = 'A1101' AND year = 2022) SELECT d.area_name, ROUND(d.k / p.pop / 10, 1) AS per_capita FROM d JOIN p ON d.area_name = p.area_name ORDER BY d.k / p.pop DESC, d.area_name
```

```sql id=with_municipalities
WITH d AS (SELECT area_name, item_code, TRY_CAST(value AS DOUBLE) AS v FROM e_stat.social_demographic_statistics.administrative_base_by_prefecture_annual WHERE item_code IN ('D310103', 'D320108') AND year = 2022 AND area_name <> '全国'), p AS (SELECT area_name, TRY_CAST(value AS DOUBLE) AS pop FROM e_stat.social_demographic_statistics.population_and_households_by_prefecture_annual WHERE item_code = 'A1101' AND year = 2022), w AS (SELECT area_name, MAX(CASE WHEN item_code = 'D310103' THEN v END) AS k, MAX(CASE WHEN item_code = 'D320108' THEN v END) AS m FROM d GROUP BY 1) SELECT w.area_name, CAST(ROUND(w.k / 1e5) AS INTEGER) AS prefecture_oku, CAST(ROUND(w.m / 1e5) AS INTEGER) AS municipalities_oku, CAST(ROUND((w.k + w.m) / 1e5) AS INTEGER) AS total_oku, ROUND((w.k + w.m) / p.pop / 10, 1) AS total_per_capita FROM w JOIN p ON w.area_name = p.area_name ORDER BY (w.k + w.m) / p.pop DESC, w.area_name
```
