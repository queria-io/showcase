---
format: 2
title: 工業地帯・工業地域の製造品出荷額ランキングは中京が70.3兆円で1位、京浜は5位
description: 2023年の製造品出荷額を9つの工業地帯・工業地域にまとめると、中京工業地帯の70.3兆円が1位で全国の18.8%を占めます。2位は阪神、3位は瀬戸内で、1997年まで1位だった京浜工業地帯は5位です。順位表と都道府県別の地図、1975年からの推移を載せています。
ogDescription: 2023年の工業地帯・工業地域の製造品出荷額は、中京70.3兆円、阪神37.8兆円、瀬戸内37.5兆円の順です。1997年まで1位だった京浜は5位です。
publishedAt: 2026-12-25
author:
  name: UD
  url: https://udus.dev
tags:
  - 製造業
  - 工業立地
  - 経済
datasets:
  - queria/e_stat
  - queria/nlftp
sources:
  - title: 統計でみる都道府県・市区町村のすがた（社会・人口統計体系）
    url: https://www.stat.go.jp/data/ssds/
    publisher: 総務省統計局
  - title: 経済構造実態調査
    url: https://www.meti.go.jp/statistics/tyo/kkj/index.html
    publisher: 総務省・経済産業省
  - title: 社会・人口統計体系 項目定義（C 経済基盤）
    url: https://www.e-stat.go.jp/koumoku/koumoku_teigi/C
    publisher: 総務省統計局
  - title: 国土数値情報（行政区域データ、2025年）
    url: https://nlftp.mlit.go.jp/ksj/gml/datalist/KsjTmplt-N03-2025.html
    publisher: 国土交通省
agentHint: 製造品出荷額等（C3401）を都道府県別に取り、工業地帯の区分を変えたとき（中京に岐阜県を足す、京浜に千葉県と埼玉県を足すなど）に順位がどう変わるかを比べて
socialAnnounce: |-
  工業地帯・工業地域の製造品出荷額を2023年の値で並べました。1位は中京の70.3兆円、1997年まで1位だった京浜は5位です。

  順位表と都道府県別の地図、1975年からの推移を載せています。
---

2023年の製造品出荷額を工業地帯・工業地域ごとにまとめると、1位は中京工業地帯の70.3兆円で、全国（373.2兆円）の18.8%を占めます。2位は阪神工業地帯の37.8兆円、3位は瀬戸内工業地域の37.5兆円、4位は関東内陸工業地域の35.4兆円です。1997年まで1位だった京浜工業地帯は27.0兆円で、5位です。

この記事では、都道府県別の製造品出荷額等を9つの工業地帯・工業地域に足し上げて、順位表、都道府県別の地図、1975年からの推移の順に載せます。

## 工業地帯・工業地域の出荷額の順位表（2023年）

```spec
{ "input": "table", "from": "zone_rank" }
```

工業地帯・工業地域の範囲には決まった定義がありません。この記事では、統計の資料集で広く使われている都道府県単位の区分を使いました。

| 区分             | 含めた都道府県                         |
| ---------------- | -------------------------------------- |
| 中京工業地帯     | 愛知県・三重県                         |
| 阪神工業地帯     | 大阪府・兵庫県                         |
| 瀬戸内工業地域   | 岡山県・広島県・山口県・香川県・愛媛県 |
| 関東内陸工業地域 | 栃木県・群馬県・埼玉県                 |
| 京浜工業地帯     | 東京都・神奈川県                       |
| 東海工業地域     | 静岡県                                 |
| 北陸工業地域     | 新潟県・富山県・石川県・福井県         |
| 京葉工業地域     | 千葉県                                 |
| 北九州工業地帯   | 福岡県                                 |

中京工業地帯の70.3兆円のうち、58.0兆円は愛知県です。愛知県だけで、2位の阪神工業地帯（大阪府19.3兆円と兵庫県18.5兆円）を上回ります。2位の阪神と3位の瀬戸内の差は0.3兆円です。

9つの区分を合わせると270.2兆円で、全国の72.4%です。残りの27.6%は、どの区分にも入らない26道府県の出荷額です。このうち茨城県は15.0兆円で、8位の京葉工業地域（15.3兆円）とほぼ同じ額で、9位の北九州工業地帯（11.6兆円）を上回ります。

## 都道府県別の製造品出荷額の地図

工業地帯・工業地域を作っている都道府県の出荷額を地図にしました。色が濃いほど出荷額が多い都道府県です。

```spec
{
  "map": [
    {
      "mark": "geo",
      "data": { "from": "pref_map" },
      "geometry": "geojson",
      "fill": "shipment",
      "label": "pref_name",
      "name": "製造品出荷額等（兆円）"
    }
  ],
  "longitude": 137,
  "latitude": 37.8,
  "zoom": 3.7
}
```

出荷額が10兆円を超えるのは12府県です。多い順に、愛知県、静岡県、大阪府、神奈川県、兵庫県、埼玉県、千葉県、茨城県、三重県、福岡県、広島県、群馬県です。茨城県を除く11府県は、9つの区分のどれかに入っています。

47都道府県の順位は次の表のとおりです。

```spec
{ "input": "table", "from": "pref_rank" }
```

## 京浜工業地帯は1997年まで1位で、2007年から5位

9つの区分のうち上位5つについて、全国の出荷額に占める割合を1975年から並べました。

```spec
{
  "plot": [
    {
      "mark": "line",
      "data": { "from": "zone_trend" },
      "x": "year",
      "y": "share",
      "stroke": "zone",
      "tip": true
    },
    { "legend": "color" }
  ],
  "colorDomain": ["中京", "阪神", "瀬戸内", "関東内陸", "京浜"],
  "colorRange": ["#ef4444", "#3b82f6", "#22c55e", "#f59e0b", "#94a3b8"],
  "colorLabel": null,
  "xLabel": "年",
  "xTickFormat": "d",
  "yLabel": "全国の出荷額に占める割合（%）",
  "yGrid": true,
  "yZero": true
}
```

1975年は京浜工業地帯が18.5%で1位、阪神が15.5%で2位、中京は11.2%で3位でした。京浜の割合は長期的に低下し、1998年に中京が京浜を上回りました。京浜は2006年に4位、2007年に5位になり、2023年は7.2%です。

中京は1975年の11.2%から2023年の18.8%まで上がりました。京浜・中京・阪神の3つを合わせた割合は、1975年の45%から2023年の36%に下がっています。3つのうち割合が上がったのは中京だけです。

東京都の出荷額は1990年の22.8兆円から2023年の8.6兆円に、神奈川県は28.0兆円から18.5兆円に減りました。同じ期間に愛知県は36.6兆円から58.0兆円に増えています。

## この数字を読むときの注意

- 区分は都道府県単位です。京浜工業地帯に千葉県や埼玉県を含める資料、中京工業地帯に岐阜県を含める資料もあり、範囲を変えると額と順位が変わります
- 製造品出荷額等は、調査の対象になる事業所の範囲が年によって違います。2019年までの工業統計調査は従業者4人以上の事業所、2020年以降は個人経営を除くすべての事業所が対象です。前後の年の額を比べるときは、この違いを含みます。全国に占める割合は、額そのものより影響を受けにくい値です
- 金額は名目で、物価の変動を除いていません

## データの出典

本記事は e-Stat [社会・人口統計体系](https://www.e-stat.go.jp/regional-statistics/ssdsview/prefectures)の都道府県別の製造品出荷額等（`C3401`）を2026年12月25日時点で集計しています。元の統計は工業統計調査、経済センサス‐活動調査、経済構造実態調査（製造業事業所調査）で、2023年の値は2024年経済構造実態調査の結果です。全国の373.2兆円は、経済産業省が公表した2023年の製造品出荷額等（373兆2,388億円）と一致します。

地図は国土交通省の[国土数値情報（行政区域データ、2025年）](https://nlftp.mlit.go.jp/ksj/gml/datalist/KsjTmplt-N03-2025.html)をQueriaが都道府県単位に加工して作成しました。

都道府県別の1事業所あたりの出荷額は、[1事業所あたりの製造品出荷額の記事](/reports/queria/manufacturing-shipment-scale-gap)にまとめています。

Queriaは、e-Statの統計を、列名・単位・文字コードを統一して公開しています。本記事で使った[都道府県別の経済基盤テーブル](/datasets/queria/e_stat/social_demographic_statistics/economic_base_by_prefecture_annual)から、区分を変えた集計を試せます。

```sql id=zone_rank
WITH z(zone, pref) AS (VALUES ('中京工業地帯', '愛知県'), ('中京工業地帯', '三重県'), ('阪神工業地帯', '大阪府'), ('阪神工業地帯', '兵庫県'), ('関東内陸工業地域', '栃木県'), ('関東内陸工業地域', '群馬県'), ('関東内陸工業地域', '埼玉県'), ('瀬戸内工業地域', '岡山県'), ('瀬戸内工業地域', '広島県'), ('瀬戸内工業地域', '山口県'), ('瀬戸内工業地域', '香川県'), ('瀬戸内工業地域', '愛媛県'), ('京浜工業地帯', '東京都'), ('京浜工業地帯', '神奈川県'), ('東海工業地域', '静岡県'), ('北陸工業地域', '新潟県'), ('北陸工業地域', '富山県'), ('北陸工業地域', '石川県'), ('北陸工業地域', '福井県'), ('京葉工業地域', '千葉県'), ('北九州工業地帯', '福岡県')), d AS (SELECT area_name, TRY_CAST(value AS DOUBLE) AS v FROM e_stat.social_demographic_statistics.economic_base_by_prefecture_annual WHERE item_code = 'C3401' AND year = 2023), n AS (SELECT v AS nat FROM d WHERE area_name = '全国'), t AS (SELECT z.zone, SUM(d.v) AS v, STRING_AGG(d.area_name, '・' ORDER BY d.v DESC) AS prefs FROM d JOIN z ON d.area_name = z.pref GROUP BY 1) SELECT CAST(ROW_NUMBER() OVER (ORDER BY t.v DESC) AS INTEGER) AS "順位", t.zone AS "工業地帯・工業地域", ROUND(t.v / 1e6, 1) AS "製造品出荷額等（兆円）", ROUND(t.v / n.nat * 100, 1) AS "全国に占める割合（%）", t.prefs AS "都道府県" FROM t, n ORDER BY t.v DESC
```

```sql id=pref_map
WITH d AS (SELECT area_name, TRY_CAST(value AS DOUBLE) AS v FROM e_stat.social_demographic_statistics.economic_base_by_prefecture_annual WHERE item_code = 'C3401' AND year = 2023 AND area_name <> '全国') SELECT b.prefecture AS pref_name, ST_AsGeoJSON(b.geometry) AS geojson, ROUND(d.v / 1e6, 1) AS shipment FROM nlftp.boundary.prefectures b JOIN d ON b.prefecture = d.area_name
```

```sql id=pref_rank
WITH z(zone, pref) AS (VALUES ('中京', '愛知県'), ('中京', '三重県'), ('阪神', '大阪府'), ('阪神', '兵庫県'), ('関東内陸', '栃木県'), ('関東内陸', '群馬県'), ('関東内陸', '埼玉県'), ('瀬戸内', '岡山県'), ('瀬戸内', '広島県'), ('瀬戸内', '山口県'), ('瀬戸内', '香川県'), ('瀬戸内', '愛媛県'), ('京浜', '東京都'), ('京浜', '神奈川県'), ('東海', '静岡県'), ('北陸', '新潟県'), ('北陸', '富山県'), ('北陸', '石川県'), ('北陸', '福井県'), ('京葉', '千葉県'), ('北九州', '福岡県')), d AS (SELECT area_name, TRY_CAST(value AS DOUBLE) AS v FROM e_stat.social_demographic_statistics.economic_base_by_prefecture_annual WHERE item_code = 'C3401' AND year = 2023 AND area_name <> '全国') SELECT CAST(ROW_NUMBER() OVER (ORDER BY d.v DESC) AS INTEGER) AS "順位", d.area_name AS "都道府県", ROUND(d.v / 1e6, 1) AS "製造品出荷額等（兆円）", COALESCE(z.zone, '') AS "区分" FROM d LEFT JOIN z ON d.area_name = z.pref ORDER BY d.v DESC
```

```sql id=zone_trend
WITH z(zone, pref) AS (VALUES ('中京', '愛知県'), ('中京', '三重県'), ('阪神', '大阪府'), ('阪神', '兵庫県'), ('関東内陸', '栃木県'), ('関東内陸', '群馬県'), ('関東内陸', '埼玉県'), ('瀬戸内', '岡山県'), ('瀬戸内', '広島県'), ('瀬戸内', '山口県'), ('瀬戸内', '香川県'), ('瀬戸内', '愛媛県'), ('京浜', '東京都'), ('京浜', '神奈川県')), d AS (SELECT year, area_name, TRY_CAST(value AS DOUBLE) AS v FROM e_stat.social_demographic_statistics.economic_base_by_prefecture_annual WHERE item_code = 'C3401' AND year <= 2023 AND TRY_CAST(value AS DOUBLE) IS NOT NULL), n AS (SELECT year, v AS nat FROM d WHERE area_name = '全国') SELECT d.year, z.zone, ROUND(SUM(d.v) / ANY_VALUE(n.nat) * 100, 1) AS share, ROUND(SUM(d.v) / 1e6, 1) AS shipment FROM d JOIN z ON d.area_name = z.pref JOIN n ON d.year = n.year GROUP BY 1, 2 ORDER BY 1, 2
```
