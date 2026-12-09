---
format: 2
title: 公共スポーツ施設が全国平均より多い35県のうち34県は、人口の減り方も全国平均より大きい
description: e-Statの社会体育施設データで、人口10万人あたりの公共スポーツ施設数と人口増減率を都道府県別に比較しました。最も多い秋田県は90.7施設で、最も少ない大阪府の約6.7倍です。施設数と2010〜2021年の人口増減率の相関係数は約マイナス0.7でした。
publishedAt: 2026-06-06
updatedAt: 2026-11-21
author:
  name: UD
  url: https://udus.dev
tags:
  - スポーツ
  - 公共施設
  - 地域格差
datasets:
  - queria/e_stat
sources:
  - title: 社会・人口統計体系
    url: https://www.e-stat.go.jp/regional-statistics/ssdsview
    publisher: 総務省統計局
  - title: 社会教育調査
    url: https://www.mext.go.jp/b_menu/toukei/chousa02/shakai/index.htm
    publisher: 文部科学省
agentHint: 公共スポーツ施設を種別ごと（G3102の内訳）に分けて、秋田県と大阪府で人口10万人あたりの数を比べて、どの種別で供給差が大きいか見て
socialAnnounce: |-
  公共スポーツ施設の供給量と人口減少を、都道府県別に重ねてみました。

  供給が多い県ほど人口も減っていて、施設の統廃合をどこから検討すべきかが見えてきます。
  Queriaは行政のオープンデータを業務で使える形に整えて公開しています
---

人口10万人あたりの公共スポーツ施設数は、最も多い秋田県が90.7施設、最も少ない大阪府が13.6施設で、約6.7倍の差があります。人口あたりの施設数と2010〜2021年の人口増減率の相関係数は約マイナス0.7で、施設が多い県ほど人口が減っています。全国平均（36.4施設）より施設が多い35県のうち34県は、人口の減り方も全国平均（マイナス2.0%）より大きくなっていました。

体育館や運動広場、屋内プールといった公共スポーツ施設の多くは、高度経済成長期から1990年代にかけて整備され、いま一斉に更新時期を迎えています。自治体の公共施設マネジメント担当者が施設の維持・統廃合を検討するときは、自分の地域が全国と比較してどれだけの施設を持っているかを確認する必要があります。この記事では、[e-Stat「社会・人口統計体系」](https://www.e-stat.go.jp/regional-statistics/ssdsview) の都道府県別文化・スポーツデータ（`culture_and_sports_by_prefecture_annual` テーブル）を使い、公共スポーツ施設の数を都道府県別に集計しました。社会体育施設に関する主なカテゴリは次のとおりです。

| コード  | 内容                               |
| ------- | ---------------------------------- |
| G3102   | 社会体育施設数                     |
| G310203 | 多目的運動広場数（公共）           |
| G310206 | 体育館数（公共）                   |
| G310202 | 野球場・ソフトボール場数（公共）   |
| G310204 | 水泳プール数（屋内、屋外）（公共） |

このデータで分かるのは施設の数だけで、大規模アリーナと小さな地区体育館も同じ1施設として数えられています。学校の体育館やグラウンドの開放分、民間のスポーツクラブは含みません。

## 全国の公共スポーツ施設は、2005年から約5%減った

社会体育施設数（`G3102`）の全国の総数の推移です。このデータは文部科学省の社会教育調査にもとづいていて、調査がおおむね3年ごとなので、調査実施年の値をつないでいます。

```spec
{
  "plot": [
    {
      "mark": "line",
      "data": {
        "from": "facility_trend"
      },
      "x": "year",
      "y": "total",
      "stroke": "#7c3aed",
      "tip": true
    },
    {
      "mark": "dot",
      "data": {
        "from": "facility_trend"
      },
      "x": "year",
      "y": "total",
      "tip": true,
      "fill": "#7c3aed"
    }
  ],
  "xLabel": "調査年",
  "xTickFormat": "d",
  "yLabel": "社会体育施設数（施設）",
  "yGrid": true
}
```

全国の公共スポーツ施設数は、1999年以降おおむね4万6千〜4万8千施設で推移しています。2005年の約4万8千施設が最も多く、その後は緩やかに減り、2021年は45,658施設で、2005年から約5%減りました。人口減少と財政の制約のなかで、新設より統廃合・複合化が進んでいると考えられます。

## 最も多いのは多目的運動広場で、体育館、野球場・ソフトボール場が続く

社会体育施設は、種目ごとの施設の合計です。2021年時点で施設数の多い種類を並べました。`G3102` の下位コードだけを集計し、施設数が0の種別を除いた上位10種類です。

```spec
{
  "plot": [
    {
      "mark": "barX",
      "data": {
        "from": "facility_type"
      },
      "x": "cnt",
      "y": "facility_type",
      "sort": {
        "y": "data"
      },
      "fill": "#7c3aed",
      "tip": true
    }
  ],
  "xLabel": "施設数（公共・2021年）",
  "xGrid": true,
  "xZero": true,
  "yLabel": "",
  "height": 340
}
```

最も多いのは多目的運動広場（7,711施設）で、体育館（7,145施設）、野球場・ソフトボール場（6,150施設）が続きます。屋外の運動スペースが上位に並びます。屋内プールやテニスコート、武道場なども一定数あり、種目ごとに維持コストや更新単価は大きく異なります。施設マネジメントでは、この種別の構成をもとに優先順位を付ける必要があります。

## 人口10万人あたりでは、秋田県が90.7施設で大阪府の約6.7倍

施設の総数を都道府県の人口で割り、人口10万人あたりの公共スポーツ施設数を出しました。人口は推計人口（`A1101`）を使い、47都道府県を上位10・中間27・下位10の3グループに分けて並べています。

```spec
{
  "plot": [
    {
      "mark": "barX",
      "data": {
        "from": "pref_top"
      },
      "x": "per_100k",
      "y": "area_name",
      "sort": {
        "y": "data"
      },
      "fill": {
        "sql": "'上位10'"
      },
      "tip": true
    },
    {
      "mark": "barX",
      "data": {
        "from": "pref_mid"
      },
      "x": "per_100k",
      "y": "area_name",
      "sort": {
        "y": "data"
      },
      "fill": {
        "sql": "'中間'"
      },
      "tip": true
    },
    {
      "mark": "barX",
      "data": {
        "from": "pref_bottom"
      },
      "x": "per_100k",
      "y": "area_name",
      "sort": {
        "y": "data"
      },
      "fill": {
        "sql": "'下位10'"
      },
      "tip": true
    },
    {
      "legend": "color"
    }
  ],
  "colorDomain": [
    "上位10",
    "中間",
    "下位10"
  ],
  "colorRange": [
    "#7c3aed",
    "#c4b5fd",
    "#94a3b8"
  ],
  "colorLabel": null,
  "xLabel": "人口10万人あたり公共スポーツ施設数",
  "xGrid": true,
  "xZero": true,
  "yLabel": "都道府県",
  "yReverse": true,
  "height": 980
}
```

最も多いのは秋田県（90.7施設）で、鳥取県（90.2施設）、長野県（89.9施設）が続きます。最も少ないのは大阪府（13.6施設）で、東京都（15.9施設）、神奈川県（17.2施設）と大都市が下位に並びます。秋田県と大阪府の差は約6.7倍です。

施設の総数は大阪府が1,194施設、秋田県が857施設で、大阪府のほうが多くなっています。人口が約9倍異なるので、人口あたりでは秋田県のほうが多くなります。

## 人口が多い県ほど、人口あたりの施設数は少ない

横軸に人口、縦軸に人口10万人あたりの施設数を取った散布図です。

```spec
{
  "plot": [
    {
      "mark": "dot",
      "data": {
        "from": "pref_scatter"
      },
      "x": "pop_man",
      "y": "per_100k",
      "fill": "#7c3aed",
      "r": 4.5,
      "tip": true,
      "channels": {
        "area_name": "area_name"
      }
    }
  ],
  "xLabel": "人口（万人）",
  "xGrid": true,
  "yLabel": "人口10万人あたり施設数",
  "yGrid": true
}
```

人口が多い県ほど、人口あたりの施設数は少なくなっています。人口100万人未満の県の多くは60〜90施設で、人口500万人を超える大都市圏は20施設前後です。

北海道は人口が約518万人と多いものの、71.9施設と多くなっています。住む場所が広く分散しているので、住民が利用できる範囲に施設を置くには多くの施設が必要になるためと考えられます。人口あたりの施設数は面積や人口密度を考慮していないので、可住地が広い道県では高く出ます。

## 施設が全国平均より多い35県のうち34県は、人口の減り方も全国平均より大きい

施設マネジメントでは、今後の利用者の増減も判断材料になります。総務省は全自治体に[公共施設等総合管理計画](https://www.soumu.go.jp/iken/koushinhiyou.html)の策定を求めており、この計画では人口の見通しと施設の保有量を比較して、施設の量と配置を見直します。

横軸に2010年から2021年の人口増減率、縦軸に人口10万人あたりの施設数を取り、47都道府県の平均（36.4施設、人口増減率マイナス2.0%）の線で4つの領域に分けました。この線は47都道府県の平均で、制度上定められた基準ではありません。点の色は、全国平均より施設が多い県（赤）と少ない県（青）を表します。

```spec
{
  "plot": [
    {
      "mark": "dot",
      "data": {
        "from": "quad_high"
      },
      "x": "pop_chg",
      "y": "per_100k",
      "fill": {
        "sql": "'供給が全国平均より多い'"
      },
      "r": 4.5,
      "tip": true,
      "channels": {
        "area_name": "area_name"
      }
    },
    {
      "mark": "dot",
      "data": {
        "from": "quad_low"
      },
      "x": "pop_chg",
      "y": "per_100k",
      "fill": {
        "sql": "'供給が全国平均より少ない'"
      },
      "r": 4.5,
      "tip": true,
      "channels": {
        "area_name": "area_name"
      }
    },
    {
      "mark": "ruleX",
      "data": [
        {}
      ],
      "x": -2,
      "stroke": "#94a3b8",
      "strokeDasharray": "6,4"
    },
    {
      "mark": "ruleY",
      "data": [
        {}
      ],
      "y": 36.4,
      "x1": -15,
      "x2": 9,
      "stroke": "#94a3b8",
      "strokeDasharray": "6,4"
    },
    {
      "mark": "text",
      "data": [
        {
          "text_value": "全国平均 -2.0%"
        }
      ],
      "x": -2,
      "y": 99,
      "fill": "#64748b",
      "text": "text_value",
      "fontSize": 10,
      "textAnchor": "start"
    },
    {
      "mark": "text",
      "data": [
        {
          "text_value": "全国平均 36.4施設"
        }
      ],
      "x": 8.5,
      "y": 36.4,
      "fill": "#64748b",
      "text": "text_value",
      "fontSize": 10,
      "textAnchor": "end"
    },
    {
      "mark": "text",
      "data": [
        {
          "text_value": "供給多い × 人口減\n統廃合・複合化の検討余地"
        }
      ],
      "x": -14.5,
      "y": 92,
      "fill": "#ef4444",
      "text": "text_value",
      "fontSize": 11,
      "textAnchor": "start"
    },
    {
      "mark": "text",
      "data": [
        {
          "text_value": "供給少ない × 人口維持・増\n拡充・利便性向上の余地"
        }
      ],
      "x": 8.5,
      "y": 6,
      "fill": "#3b82f6",
      "text": "text_value",
      "fontSize": 11,
      "textAnchor": "end"
    },
    {
      "legend": "color"
    }
  ],
  "colorDomain": [
    "供給が全国平均より多い",
    "供給が全国平均より少ない"
  ],
  "colorRange": [
    "#ef4444",
    "#3b82f6"
  ],
  "colorLabel": null,
  "xLabel": "人口増減率（2010→2021年・%）",
  "xGrid": true,
  "xDomain": [
    -15,
    9
  ],
  "yLabel": "人口10万人あたり施設数",
  "yGrid": true,
  "yDomain": [
    0,
    100
  ],
  "xZero": true,
  "yZero": true,
  "height": 400
}
```

人口あたりの施設数と人口増減率の相関係数は約マイナス0.7で、人口あたりの施設が多い県ほど人口が減っています。秋田県（90.7施設・人口マイナス13.0%）や島根県（78.8施設・人口マイナス7.3%）は左上にあり、全国平均の2倍を超える施設を持ちながら人口が減っています。施設をそのまま維持すると、住民1人あたりの維持・更新の負担が大きくなります。

全国平均より施設が多い35県のうち34県は、人口の減り方も全国平均（マイナス2.0%）より大きく、左上の領域にあります。東京都（15.9施設・人口プラス6.5%）や沖縄県（29.6施設・人口プラス5.4%）は右下にあり、施設が少ないので、利用機会の確保や施設の利便性向上が課題になります。

## 自分の県がどの領域にあるかで、検討する方向が変わる

- 左上（施設が多く、人口が減っている）: 統廃合・複合化・広域での共同利用を優先して検討する。更新単価の高いプールや体育館から、近隣施設との統合や民間活用ができるかを確認する
- 左下（施設が少なく、人口が減っている）: 残す施設を絞り込み、機能の集約と老朽化対策に予算を充てる
- 右下（施設が少なく、人口が維持・増加している）: 施設が不足していないかを確認する。種別の構成を見て、住民の利用が多い施設の利便性向上や利用時間の拡大を検討する

どの領域でも、運動広場・体育館・プールなど施設の種別ごとに維持コストと更新時期は異なります。自分の県の施設数の順位と人口の推移を、公共施設等総合管理計画の見直しに反映できます。都道府県単位の集計なので、県内のどの市町村に施設が多いかは、市町村単位のデータで確認する必要があります。

## データの出典

本記事は総務省統計局の[社会・人口統計体系](https://www.e-stat.go.jp/regional-statistics/ssdsview)に収録された都道府県別の文化・スポーツデータと人口データを、2026年7月11日時点で取得して集計しています。施設数の元データは文部科学省の[社会教育調査](https://www.mext.go.jp/b_menu/toukei/chousa02/shakai/index.htm)で、推移のグラフは1999・2002・2005・2008・2011・2015・2018・2021年の調査実施年をつないでいます。人口増減率は2010年と2021年の推計人口から計算しています。

Queriaは、e-Statの社会・人口統計体系の列名・単位・文字コードを統一し、テーブルと列の説明をつけて公開しています。本記事で使った[都道府県別の文化・スポーツ施設データ](/datasets/queria/e_stat/social_demographic_statistics/culture_and_sports_by_prefecture_annual)から、自分の県の施設数と人口の推移を全国平均と比較し、どの領域にあるかを確認できます。

```sql id=facility_trend
SELECT year, SUM(TRY_CAST(value AS DOUBLE)) AS total FROM e_stat.social_demographic_statistics.culture_and_sports_by_prefecture_annual WHERE item_code = 'G3102' AND area_name <> '全国' AND TRY_CAST(value AS DOUBLE) IS NOT NULL AND year >= 1999 AND year <= 2021 GROUP BY year ORDER BY year
```

```sql id=facility_type
SELECT replace(split_part(item_name, '_', 2), '（公共）', '') AS facility_type, SUM(TRY_CAST(value AS DOUBLE)) AS cnt FROM e_stat.social_demographic_statistics.culture_and_sports_by_prefecture_annual WHERE item_code LIKE 'G3102%' AND item_code <> 'G3102' AND year = 2021 AND area_name <> '全国' AND TRY_CAST(value AS DOUBLE) IS NOT NULL GROUP BY facility_type HAVING SUM(TRY_CAST(value AS DOUBLE)) > 0 ORDER BY cnt DESC LIMIT 10
```

```sql id=pref_top
WITH fac AS ( SELECT area_code, area_name, MAX(TRY_CAST(value AS DOUBLE)) AS val FROM e_stat.social_demographic_statistics.culture_and_sports_by_prefecture_annual WHERE item_code = 'G3102' AND year = 2021 AND area_name <> '全国' AND TRY_CAST(value AS DOUBLE) IS NOT NULL GROUP BY area_code, area_name ), pop AS ( SELECT area_code, MAX(TRY_CAST(value AS DOUBLE)) AS val FROM e_stat.social_demographic_statistics.population_and_households_by_prefecture_annual WHERE item_code = 'A1101' AND year = 2021 AND area_name <> '全国' AND TRY_CAST(value AS DOUBLE) IS NOT NULL GROUP BY area_code ), ranked AS ( SELECT f.area_name, ROUND(f.val / p.val * 100000, 1) AS per_100k, ROW_NUMBER() OVER (ORDER BY f.val / p.val DESC, f.area_name) AS rn FROM fac f JOIN pop p ON f.area_code = p.area_code ) SELECT area_name, per_100k FROM ranked WHERE rn <= 10 ORDER BY rn
```

```sql id=pref_mid
WITH fac AS ( SELECT area_code, area_name, MAX(TRY_CAST(value AS DOUBLE)) AS val FROM e_stat.social_demographic_statistics.culture_and_sports_by_prefecture_annual WHERE item_code = 'G3102' AND year = 2021 AND area_name <> '全国' AND TRY_CAST(value AS DOUBLE) IS NOT NULL GROUP BY area_code, area_name ), pop AS ( SELECT area_code, MAX(TRY_CAST(value AS DOUBLE)) AS val FROM e_stat.social_demographic_statistics.population_and_households_by_prefecture_annual WHERE item_code = 'A1101' AND year = 2021 AND area_name <> '全国' AND TRY_CAST(value AS DOUBLE) IS NOT NULL GROUP BY area_code ), ranked AS ( SELECT f.area_name, ROUND(f.val / p.val * 100000, 1) AS per_100k, ROW_NUMBER() OVER (ORDER BY f.val / p.val DESC, f.area_name) AS rn FROM fac f JOIN pop p ON f.area_code = p.area_code ) SELECT area_name, per_100k FROM ranked WHERE rn > 10 AND rn <= 37 ORDER BY rn
```

```sql id=pref_bottom
WITH fac AS ( SELECT area_code, area_name, MAX(TRY_CAST(value AS DOUBLE)) AS val FROM e_stat.social_demographic_statistics.culture_and_sports_by_prefecture_annual WHERE item_code = 'G3102' AND year = 2021 AND area_name <> '全国' AND TRY_CAST(value AS DOUBLE) IS NOT NULL GROUP BY area_code, area_name ), pop AS ( SELECT area_code, MAX(TRY_CAST(value AS DOUBLE)) AS val FROM e_stat.social_demographic_statistics.population_and_households_by_prefecture_annual WHERE item_code = 'A1101' AND year = 2021 AND area_name <> '全国' AND TRY_CAST(value AS DOUBLE) IS NOT NULL GROUP BY area_code ), ranked AS ( SELECT f.area_name, ROUND(f.val / p.val * 100000, 1) AS per_100k, ROW_NUMBER() OVER (ORDER BY f.val / p.val DESC, f.area_name) AS rn FROM fac f JOIN pop p ON f.area_code = p.area_code ) SELECT area_name, per_100k FROM ranked WHERE rn > 37 ORDER BY rn
```

```sql id=pref_scatter
WITH fac AS ( SELECT area_code, area_name, MAX(TRY_CAST(value AS DOUBLE)) AS val FROM e_stat.social_demographic_statistics.culture_and_sports_by_prefecture_annual WHERE item_code = 'G3102' AND year = 2021 AND area_name <> '全国' AND TRY_CAST(value AS DOUBLE) IS NOT NULL GROUP BY area_code, area_name ), pop AS ( SELECT area_code, MAX(TRY_CAST(value AS DOUBLE)) AS val FROM e_stat.social_demographic_statistics.population_and_households_by_prefecture_annual WHERE item_code = 'A1101' AND year = 2021 AND area_name <> '全国' AND TRY_CAST(value AS DOUBLE) IS NOT NULL GROUP BY area_code ) SELECT f.area_name, ROUND(p.val / 10000, 1) AS pop_man, ROUND(f.val / p.val * 100000, 1) AS per_100k FROM fac f JOIN pop p ON f.area_code = p.area_code ORDER BY p.val DESC
```

```sql id=quad_high
WITH fac AS ( SELECT area_code, area_name, MAX(TRY_CAST(value AS DOUBLE)) AS val FROM e_stat.social_demographic_statistics.culture_and_sports_by_prefecture_annual WHERE item_code = 'G3102' AND year = 2021 AND area_name <> '全国' AND TRY_CAST(value AS DOUBLE) IS NOT NULL GROUP BY area_code, area_name ), p21 AS ( SELECT area_code, MAX(TRY_CAST(value AS DOUBLE)) AS p FROM e_stat.social_demographic_statistics.population_and_households_by_prefecture_annual WHERE item_code = 'A1101' AND year = 2021 AND area_name <> '全国' AND TRY_CAST(value AS DOUBLE) IS NOT NULL GROUP BY area_code ), p10 AS ( SELECT area_code, MAX(TRY_CAST(value AS DOUBLE)) AS p FROM e_stat.social_demographic_statistics.population_and_households_by_prefecture_annual WHERE item_code = 'A1101' AND year = 2010 AND area_name <> '全国' AND TRY_CAST(value AS DOUBLE) IS NOT NULL GROUP BY area_code ) SELECT f.area_name, ROUND(f.val / p21.p * 100000, 1) AS per_100k, ROUND((p21.p - p10.p) / p10.p * 100, 1) AS pop_chg FROM fac f JOIN p21 ON f.area_code = p21.area_code JOIN p10 ON f.area_code = p10.area_code WHERE f.val / p21.p * 100000 > 36.4 ORDER BY per_100k DESC
```

```sql id=quad_low
WITH fac AS ( SELECT area_code, area_name, MAX(TRY_CAST(value AS DOUBLE)) AS val FROM e_stat.social_demographic_statistics.culture_and_sports_by_prefecture_annual WHERE item_code = 'G3102' AND year = 2021 AND area_name <> '全国' AND TRY_CAST(value AS DOUBLE) IS NOT NULL GROUP BY area_code, area_name ), p21 AS ( SELECT area_code, MAX(TRY_CAST(value AS DOUBLE)) AS p FROM e_stat.social_demographic_statistics.population_and_households_by_prefecture_annual WHERE item_code = 'A1101' AND year = 2021 AND area_name <> '全国' AND TRY_CAST(value AS DOUBLE) IS NOT NULL GROUP BY area_code ), p10 AS ( SELECT area_code, MAX(TRY_CAST(value AS DOUBLE)) AS p FROM e_stat.social_demographic_statistics.population_and_households_by_prefecture_annual WHERE item_code = 'A1101' AND year = 2010 AND area_name <> '全国' AND TRY_CAST(value AS DOUBLE) IS NOT NULL GROUP BY area_code ) SELECT f.area_name, ROUND(f.val / p21.p * 100000, 1) AS per_100k, ROUND((p21.p - p10.p) / p10.p * 100, 1) AS pop_chg FROM fac f JOIN p21 ON f.area_code = p21.area_code JOIN p10 ON f.area_code = p10.area_code WHERE f.val / p21.p * 100000 <= 36.4 ORDER BY per_100k DESC
```
