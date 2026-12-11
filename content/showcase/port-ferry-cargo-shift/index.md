---
format: 2
title: 甲種港湾のフェリー貨物は13年で6,266万トン減り、その6割は宇野港と高松港の2港で起きています
description: 国土交通省の港湾調査の甲種港湾で、フェリー貨物は2010年から2023年に13.3%減りました。減少の59.6%は岡山県の宇野港と香川県の高松港で、2港は72.0%減っています。
publishedAt: 2026-12-03
author:
  name: UD
  url: https://udus.dev
tags:
  - 港湾
  - フェリー
  - 物流
datasets:
  - queria/e_stat as e_stat
sources:
  - title: 港湾調査
    url: https://www.e-stat.go.jp/statistics/00600280
    publisher: 国土交通省
agentHint: 宇野港と高松港の貨物を輸出・輸入・移出・移入別に分けて、2010年と2023年で集計して。四国と九州の他の港でも同じ減り方がないか見たい
socialAnnounce: |
  甲種港湾のフェリー貨物は2010年から2023年で13.3%減り、減少の6割は宇野港と高松港の2港でした。

  西日本で航路や発着港を選ぶ輸送企画に。
  Queriaは行政のオープンデータを業務で使える形に整えて公開しています
---

全国の甲種港湾でフェリー（原典の区分では自動車航送船）が運んだ貨物は、2010年の4億6,972万トンから2023年の4億706万トンへ、6,266万トン（13.3%）減りました。減少の59.6%に当たる3,733万トンは、岡山県の宇野港と香川県の高松港の2港で起きています。2港のフェリー貨物は5,183万トンから1,450万トンになり、72.0%減っています。

使ったのは、国土交通省の[港湾調査](https://www.e-stat.go.jp/statistics/00600280)のうち、甲種港湾の港別・年別の海上出入貨物トン数（`e_stat.port.cargo_tonnage_by_port_annual`）です。港ごとに輸出・輸入・移出・移入とその合計を持ち、この記事では合計（`flow_code` が 100）を使います。トン数は輸送形態で2つに分かれ、フェリー貨物（`ferry_tons`）とそれ以外の一般貨物（`general_tons`）の和が合計の `cargo_tons` にほぼ一致します。収録は2010〜2023年の13年で、2018年は原典の値が崩れているため含まれていません。乙種港湾も含まれません。以下の合計は、収録した港のトン数を足した値です。

## フェリー貨物の減少6,266万トンのうち、3,733万トンは宇野と高松の2港です

下の図は、港ごとのフェリー貨物の2010年から2023年への変化です。減少が大きい8港と、増加が大きい6港を示しています。

```spec title="港別のフェリー貨物の増減（2010年から2023年、万トン）"
{
  "plot": [
    {
      "mark": "barX",
      "data": { "from": "rank" },
      "x": "chg",
      "y": "port_name",
      "sort": { "y": "x" },
      "fill": "grp",
      "tip": true
    },
    { "legend": "color" }
  ],
  "colorDomain": ["減少", "増加"],
  "colorRange": ["#b2182b", "#2166ac"],
  "colorLabel": null,
  "xLabel": "フェリー貨物の増減（万トン）",
  "xGrid": true,
  "yLabel": null,
  "marginLeft": 60,
  "height": 420
}
```

減少が最も大きいのは高松港の1,948万トンで、大阪港の1,837万トン、宇野港の1,786万トンが続きます。宇野港と高松港を合わせると3,733万トンで、全国の減少の59.6%です。大阪港を加えると、減少の88.9%になります。大阪港の減り方は次の節で見るとおり、宇野港・高松港とは性質が違います。

増えた港で最大なのは北九州港の1,317万トンで、次が横須賀港の514万トン、東京港の353万トン、八戸港の347万トンです。増えた港の分を差し引いた全国の変化が、6,266万トンの減少です。

## 宇野と高松のフェリー貨物は2015年までに半分以下になり、2020年は1,303万トンまで減りました

宇野港と高松港、大阪港、北九州港と、それ以外の港に分けて、フェリー貨物の推移を見ます。2018年は収録がなく、線は2017年と2019年を直接結んでいます。

```spec title="フェリー貨物の推移（万トン）"
{
  "plot": [
    {
      "mark": "line",
      "data": { "from": "trend" },
      "x": "year",
      "y": "ferry_man",
      "stroke": "grp",
      "strokeWidth": 2,
      "tip": true
    },
    { "legend": "color" }
  ],
  "colorDomain": ["その他の港", "北九州", "大阪", "宇野・高松"],
  "colorRange": ["#94a3b8", "#2166ac", "#f59e0b", "#b2182b"],
  "colorLabel": null,
  "xLabel": "年",
  "xTickFormat": "d",
  "yLabel": "フェリー貨物（万トン）",
  "yGrid": true,
  "height": 380
}
```

宇野港と高松港の合計は、2010年の5,183万トンから2015年に2,491万トンへ減り、2020年は1,303万トンです。2023年は1,450万トンで、2020年から少し戻っています。北九州港は3,723万トンから5,040万トンへ1,317万トン増え、2010年から2023年で増えた唯一の線です。

宇野・高松・大阪・北九州を除く港の合計は、3万4,589万トンから3万2,575万トンへ5.8%減っています。2020年に3万1,686万トンまで落ち込み、2019年の3万5,062万トンには戻っていません。

## 大阪港のフェリー貨物は2023年に半分になりましたが、貨物の総量はほとんど変わっていません

大阪港のフェリー貨物は、2022年の3,463万トンから2023年の1,640万トンへ、1年で1,823万トン減りました。同じ年に一般貨物は5,093万トンから6,617万トンへ増え、合計は8,556万トンから8,257万トンです。宇野港と高松港は、2010年から2023年で合計そのものが減っています。

```spec
{
  "input": "table",
  "from": "shift"
}
```

2010年から2023年で見ると、宇野港の合計は2,691万トンから959万トンに、高松港は3,031万トンから1,525万トンになっています。2港のフェリー貨物の減少は、多くが港の貨物の総量の減少です。ただし、フェリー貨物から一般貨物へ区分が動いた分も含まれています。高松港の一般貨物は2015年の171万トンから2016年の621万トンへ1年で増え、同じ年にフェリー貨物は1,602万トンから1,333万トンになりました。2010年から2023年の一般貨物の増加は、宇野港が53万トン、高松港が442万トンで、2港のフェリー貨物の減少3,733万トンの13%に当たります。

大阪港は総量が変わらず、フェリーと一般貨物の内訳だけが2023年に動いています。フェリー貨物が実際に半分になったのか、原典の集計上の区分が変わったのかは、この表だけでは判断できません。大阪港の1,837万トンは、全国の減少6,266万トンの29.3%に入っています。

## 自分の航路の発着港に置き換えると、同じ集計ができます

次の SQL は、自社の航路の発着港を `port_name IN (...)` に書くと、その港の合計・フェリー貨物・一般貨物の推移を出します。港名は `port_name` の値（宇野、高松、北九州など）で書きます。

```sql
SELECT year, ROUND(SUM(cargo_tons) / 1e4) AS total_man,
  ROUND(SUM(ferry_tons) / 1e4) AS ferry_man, ROUND(SUM(general_tons) / 1e4) AS general_man
FROM e_stat.port.cargo_tonnage_by_port_annual
WHERE area_level = 3 AND flow_code = 100 AND port_name IN ('高松', '北九州')
GROUP BY year ORDER BY year
```

- 西日本で長距離輸送の発着港を検討する輸送企画担当者は、自社が使う航路の両端の港の推移を並べ、貨物が減っている港と増えている港を確認できます
- 輸出・輸入・移出・移入（`flow_code` が 110〜140）に分けると、国内向けと海外向けのどちらで減ったかを港ごとに確認できます
- 港の合計（`cargo_tons`）とフェリー貨物（`ferry_tons`）を並べると、フェリー貨物の減少が港全体の減少なのか、内訳の変化なのかを区別できます

## データの出典

国土交通省の[港湾調査](https://www.e-stat.go.jp/statistics/00600280)の甲種港湾の海上出入貨物（トン数総数表）を、e-Stat から取得したデータを2026-12-03時点で集計しています。数値はすべて年の値で、単位はトン（記事中は万トン）です。


Queriaは、国土交通省の港湾調査の港別・年別のトン数を、列名・単位・年を揃えて公開しています。データを集めて加工する手間をかけずに、記事で使った[港別の海上出入貨物トン数のテーブル](/datasets/queria/e_stat/port/cargo_tonnage_by_port_annual)から、自社の航路の発着港の推移を確認できます。

```sql id=nation
-- 全国（収録した甲種港湾の合計）の変化。単位は万トン
WITH t AS (
  SELECT year, SUM(cargo_tons) AS total, SUM(ferry_tons) AS ferry, SUM(general_tons) AS gen,
    SUM(ferry_tons) FILTER (WHERE port_name IN ('宇野', '高松')) AS uk,
    SUM(ferry_tons) FILTER (WHERE port_name = '大阪') AS osaka,
    SUM(ferry_tons) FILTER (WHERE port_name = '北九州') AS kita,
    SUM(ferry_tons) FILTER (WHERE port_name NOT IN ('宇野', '高松', '大阪', '北九州')) AS rest
  FROM e_stat.port.cargo_tonnage_by_port_annual
  WHERE area_level = 3 AND flow_code = 100
  GROUP BY year
)
SELECT ROUND(a.total / 1e4) AS total10, ROUND(b.total / 1e4) AS total23,
  ROUND((b.total / a.total - 1) * 100, 1) AS total_pct,
  ROUND(a.ferry / 1e4) AS ferry10, ROUND(b.ferry / 1e4) AS ferry23,
  ROUND((b.ferry - a.ferry) / 1e4) AS ferry_d, ROUND((b.ferry / a.ferry - 1) * 100, 1) AS ferry_pct,
  ROUND((b.gen / a.gen - 1) * 100, 1) AS gen_pct,
  ROUND(a.uk / 1e4) AS uk10, ROUND(b.uk / 1e4) AS uk23, ROUND((b.uk - a.uk) / 1e4) AS uk_d,
  ROUND((b.uk / a.uk - 1) * 100, 1) AS uk_pct, ROUND((b.uk - a.uk) * 100 / (b.ferry - a.ferry), 1) AS uk_share,
  ROUND((b.osaka - a.osaka) / 1e4) AS osaka_d, ROUND((b.osaka - a.osaka) * 100 / (b.ferry - a.ferry), 1) AS osaka_share,
  ROUND(a.kita / 1e4) AS kita10, ROUND(b.kita / 1e4) AS kita23, ROUND((b.kita - a.kita) / 1e4) AS kita_d,
  ROUND(a.rest / 1e4) AS rest10, ROUND(b.rest / 1e4) AS rest23, ROUND((b.rest / a.rest - 1) * 100, 1) AS rest_pct
FROM t a, t b
WHERE a.year = 2010 AND b.year = 2023
```

```sql id=rank
-- 港別のフェリー貨物の増減（2010年→2023年、万トン）。減少の上位8港と増加の上位6港
WITH p AS (
  SELECT port_name, prefecture,
    COALESCE(SUM(ferry_tons) FILTER (WHERE year = 2010), 0) AS a,
    COALESCE(SUM(ferry_tons) FILTER (WHERE year = 2023), 0) AS b
  FROM e_stat.port.cargo_tonnage_by_port_annual
  WHERE area_level = 3 AND flow_code = 100
  GROUP BY 1, 2
), d AS (
  SELECT port_name, prefecture, ROUND(a / 1e4) AS ferry10, ROUND(b / 1e4) AS ferry23, ROUND((b - a) / 1e4) AS chg
  FROM p WHERE a > 0 OR b > 0
), r AS (
  SELECT *, ROW_NUMBER() OVER (ORDER BY chg, port_name) AS rd, ROW_NUMBER() OVER (ORDER BY chg DESC, port_name) AS ru FROM d
)
SELECT port_name, prefecture, ferry10, ferry23, chg, CASE WHEN chg < 0 THEN '減少' ELSE '増加' END AS grp
FROM r
WHERE rd <= 8 OR ru <= 6
ORDER BY chg
```

```sql id=trend
-- フェリー貨物の推移（万トン）。宇野と高松は2港の合計
SELECT CASE WHEN port_name IN ('宇野', '高松') THEN '宇野・高松' WHEN port_name = '大阪' THEN '大阪'
    WHEN port_name = '北九州' THEN '北九州' ELSE 'その他の港' END AS grp,
  year, ROUND(SUM(ferry_tons) / 1e4) AS ferry_man
FROM e_stat.port.cargo_tonnage_by_port_annual
WHERE area_level = 3 AND flow_code = 100
GROUP BY ALL
ORDER BY grp, year
```

```sql id=shift
-- 宇野・高松・大阪の合計・フェリー・一般貨物（万トン）
SELECT port_name AS '港', year AS '年',
  ROUND(cargo_tons / 1e4) AS '合計',
  ROUND(COALESCE(ferry_tons, 0) / 1e4) AS 'フェリー貨物',
  ROUND(COALESCE(general_tons, 0) / 1e4) AS '一般貨物'
FROM e_stat.port.cargo_tonnage_by_port_annual
WHERE area_level = 3 AND flow_code = 100
  AND ((port_name IN ('宇野', '大阪') AND year IN (2010, 2022, 2023))
    OR (port_name = '高松' AND year IN (2010, 2015, 2016, 2022, 2023)))
ORDER BY CASE port_name WHEN '宇野' THEN 1 WHEN '高松' THEN 2 ELSE 3 END, year
```
