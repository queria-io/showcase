---
format: 2
title: 熊本県の大口の電力需要は、2023年末から2年8か月で20.8%増えた
description: 資源エネルギー庁の都道府県別電力需要を12か月移動累計で集計しました。特別高圧の需要は全国で9年に4.8%減った一方、2016年度から2023年度に二桁増えた県が5つあり、熊本県は2023年12月から2026年8月に20.8%増えています。
ogDescription: 資源エネルギー庁の都道府県別電力需要を12か月移動累計で集計し、2016年度から2023年度に特別高圧の需要が二桁増えた5県の推移を比較しました。
publishedAt: 2026-08-05
updatedAt: 2026-12-14
author:
  name: UD
  url: https://udus.dev
tags:
  - 電力
  - 製造業
  - 企業誘致
datasets:
  - queria/enecho
  - queria/e_stat
sources:
  - title: 電力調査統計
    url: https://www.enecho.meti.go.jp/statistics/electric_power/ep002/
    publisher: 経済産業省 資源エネルギー庁
  - title: 社会・人口統計体系
    url: https://www.e-stat.go.jp/statistics/00200502
    publisher: 総務省
  - title: 経済構造実態調査
    url: https://www.stat.go.jp/data/kkj/gaiyo.html
    publisher: 総務省・経済産業省
  - title: 工業統計調査
    url: https://www.meti.go.jp/statistics/tyo/kougyo/result-2.html
    publisher: 経済産業省
  - title: 社会・人口統計体系 項目定義
    url: https://www.e-stat.go.jp/koumoku/koumoku_teigi/C
    publisher: 総務省
  - title: 電気事業制度について
    url: https://www.enecho.meti.go.jp/category/electricity_and_gas/electric/summary/
    publisher: 経済産業省 資源エネルギー庁
agentHint: 三重県と鹿児島県の特別高圧の電力需要を2016年4月から月ごとに出して。12か月移動累計にして、水準が動き出した月も教えて。
socialAnnounce: |-
  資源エネルギー庁の都道府県別電力需要を月ごとに追いました。

  大口の需要が2016年度から2023年度に二桁増えたのは5県で、熊本県は2023年末から2年8か月で20.8%増えました。
  Queriaは行政のオープンデータを業務で使える形に整えて公開しています。
---

熊本県の特別高圧の電力需要は、直近12か月の合計で2023年12月の2,841GWhから2026年8月の3,433GWhへ、2年8か月で20.8%増えました。特別高圧の需要は全国では2016年度から2025年度に4.8%減っていますが、2016年度から2023年度に二桁増えた県が岩手県・長崎県・三重県・熊本県・鹿児島県の5つあります。製造品出荷額等は47都道府県のうち46で増えた一方、そのうち36では特別高圧の電力需要が減っていました。

資源エネルギー庁の[電力調査統計](https://www.enecho.meti.go.jp/statistics/electric_power/ep002/)には、都道府県別の電力需要実績が2016年4月から2026年8月まで、月ごとに収録されています（`power_demand_by_prefecture_monthly`）。小売電気事業者が供給した電力量を、契約の電圧区分で3つに分けたものです。

| 列                      | 区分     |
| ----------------------- | -------- |
| `extra_high_demand_mwh` | 特別高圧 |
| `high_demand_mwh`       | 高圧     |
| `low_demand_mwh`        | 低圧     |

この記事では特別高圧を集計しました。3区分のうち契約の規模が最も大きい区分で、電力の小売自由化も[使用最大電力2,000kW以上の需要家](https://www.enecho.meti.go.jp/category/electricity_and_gas/electric/summary/)から始まり、50kW以上、2016年4月の全面自由化へと対象が広がりました。区分は契約の電圧だけで分けているので、業種の区別はなく、製造業以外の需要家も同じ区分に入っています。電力需要実績は小売電気事業者が供給した分なので、事業所が自家発電で使う電力は含まず、系統から買う量が変わると、使う電力の総量が同じでもこの値は変わります。

## 特別高圧の需要が二桁増えた5県は、増えた時期がそれぞれ違う

月ごとの値をそのまま並べると夏と冬が高くなります。直近12か月を合計すると1年分の季節がすべて入るので、季節による変動を除いた水準の変化が分かります。この12か月移動累計を2017年3月から2026年8月まで並べたのが次の図です。県によって水準が5倍以上違うので、縦軸は対数目盛にしています。線の傾きが同じなら増加率も同じです。

対象は、2016年度から2023年度にかけて特別高圧の需要が二桁増えた岩手県・長崎県・三重県・熊本県・鹿児島県の5県です。

```spec
{
  "plot": [
    {
      "mark": "line",
      "data": {
        "from": "ramp"
      },
      "x": "t",
      "y": "iwate",
      "stroke": {
        "sql": "'岩手県'"
      },
      "tip": true,
      "channels": {
        "名称": "label"
      }
    },
    {
      "mark": "line",
      "data": {
        "from": "ramp"
      },
      "x": "t",
      "y": "kumamoto",
      "stroke": {
        "sql": "'熊本県'"
      },
      "tip": true,
      "channels": {
        "名称": "label"
      }
    },
    {
      "mark": "line",
      "data": {
        "from": "ramp"
      },
      "x": "t",
      "y": "nagasaki",
      "stroke": {
        "sql": "'長崎県'"
      },
      "tip": true,
      "channels": {
        "名称": "label"
      }
    },
    {
      "mark": "line",
      "data": {
        "from": "ramp"
      },
      "x": "t",
      "y": "kagoshima",
      "stroke": {
        "sql": "'鹿児島県'"
      },
      "tip": true,
      "channels": {
        "名称": "label"
      }
    },
    {
      "mark": "line",
      "data": {
        "from": "ramp"
      },
      "x": "t",
      "y": "mie",
      "stroke": {
        "sql": "'三重県'"
      },
      "tip": true,
      "channels": {
        "名称": "label"
      }
    },
    {
      "legend": "color"
    }
  ],
  "colorDomain": [
    "岩手県",
    "熊本県",
    "長崎県",
    "鹿児島県",
    "三重県"
  ],
  "colorRange": [
    "#22c55e",
    "#ec4899",
    "#3b82f6",
    "#f97316",
    "#7c3aed"
  ],
  "colorLabel": null,
  "xLabel": "年",
  "xTickFormat": "d",
  "yLabel": "特別高圧の電力需要・直近12か月の合計（GWh・対数目盛）",
  "yGrid": true,
  "yScale": "log",
  "height": 320
}
```

5県とも2016年度から2023年度で増えていますが、増えた時期はそれぞれ違います。岩手県は系列の底である2019年7月の1,421GWhから2023年1月の2,405GWhまで、42か月で69.2%増えました。そのあと2024年1月の2,376GWhまで1年ほど横ばいで、2026年8月には2,773GWhへ再び増え、系列で最も多くなりました。長崎県は2020年5月の1,403GWhから2025年1月の2,052GWhまで46.3%増え、その後は2026年8月の2,111GWhまで緩やかに増え、系列で最も多くなりました。

鹿児島県は最も早く、系列の始まりである2017年3月の1,445GWhから2019年10月の1,589GWhまで上がったあと、2021年2月に1,528GWhまで下がり、2026年3月に系列で最も多い1,663GWhへ戻しました。2026年8月は1,644GWhです。三重県は5県のなかで水準が最も高く、2017年3月の7,628GWhから2022年の9,524GWhまで伸びたあと、2025年7月の9,416GWhからは毎月下がり、2026年8月は9,164GWhです。熊本県は2017年3月の2,472GWhから2018年9月の2,714GWhまでと、2021年2月の2,587GWhから2023年2月の2,882GWhまでの2度伸びたあと、2023年は1年を通じて2,841〜2,882GWhの範囲で推移しました。2024年に入ってから再び増え、2025年7月の3,366GWhから11月の3,308GWhへいったん下がったあと、2026年7月に3,461GWhの最大になり、8月は3,433GWhへ下がりました。2023年12月の2,841GWhと比較すると、2026年8月までの2年8か月で20.8%の増加です。

5県それぞれの、直近12か月の合計が最も小さかった月と最も大きかった月、最新の月は次のとおりです。

```sql id=ramp_points
WITH r AS (SELECT prefecture, year_month, year, month, SUM(extra_high_demand_mwh) OVER (PARTITION BY prefecture ORDER BY year_month ROWS BETWEEN 11 PRECEDING AND CURRENT ROW) / 1000 AS eh12, ROW_NUMBER() OVER (PARTITION BY prefecture ORDER BY year_month) AS seq FROM enecho.electric_power.power_demand_by_prefecture_monthly WHERE prefecture IN ('岩手県', '熊本県', '長崎県', '鹿児島県', '三重県')), s AS (SELECT *, printf('%d年%d月', year, month) AS label, ROW_NUMBER() OVER (PARTITION BY prefecture ORDER BY eh12, year_month) AS lo, ROW_NUMBER() OVER (PARTITION BY prefecture ORDER BY eh12 DESC, year_month) AS hi, ROW_NUMBER() OVER (PARTITION BY prefecture ORDER BY year_month DESC) AS last FROM r WHERE seq >= 12) SELECT prefecture AS '県', MAX(CASE WHEN lo = 1 THEN label END) AS '最小の月', ROUND(MAX(CASE WHEN lo = 1 THEN eh12 END)) AS '最小(GWh)', MAX(CASE WHEN hi = 1 THEN label END) AS '最大の月', ROUND(MAX(CASE WHEN hi = 1 THEN eh12 END)) AS '最大(GWh)', MAX(CASE WHEN last = 1 THEN label END) AS '最新の月', ROUND(MAX(CASE WHEN last = 1 THEN eh12 END)) AS '最新(GWh)' FROM s GROUP BY prefecture ORDER BY prefecture
```

```sql id=table_1
SELECT * FROM ramp_points
```

```spec
{
  "input": "table",
  "from": "table_1"
}
```

## 全国の特別高圧の需要は、9年で4.8%減った

5県の増加と比較するため、3つの区分それぞれについて、47都道府県の合計を年度ごとに集計しました。

```spec
{
  "plot": [
    {
      "mark": "line",
      "data": {
        "from": "national"
      },
      "x": "fiscal_year",
      "y": "extra_high_twh",
      "stroke": {
        "sql": "'特別高圧'"
      },
      "tip": true
    },
    {
      "mark": "dot",
      "data": {
        "from": "national"
      },
      "x": "fiscal_year",
      "y": "extra_high_twh",
      "tip": true,
      "fill": {
        "sql": "'特別高圧'"
      }
    },
    {
      "mark": "line",
      "data": {
        "from": "national"
      },
      "x": "fiscal_year",
      "y": "high_twh",
      "stroke": {
        "sql": "'高圧'"
      },
      "tip": true
    },
    {
      "mark": "dot",
      "data": {
        "from": "national"
      },
      "x": "fiscal_year",
      "y": "high_twh",
      "tip": true,
      "fill": {
        "sql": "'高圧'"
      }
    },
    {
      "mark": "line",
      "data": {
        "from": "national"
      },
      "x": "fiscal_year",
      "y": "low_twh",
      "stroke": {
        "sql": "'低圧'"
      },
      "tip": true
    },
    {
      "mark": "dot",
      "data": {
        "from": "national"
      },
      "x": "fiscal_year",
      "y": "low_twh",
      "tip": true,
      "fill": {
        "sql": "'低圧'"
      }
    },
    {
      "legend": "color"
    }
  ],
  "colorDomain": [
    "特別高圧",
    "高圧",
    "低圧"
  ],
  "colorRange": [
    "#3b82f6",
    "#f97316",
    "#94a3b8"
  ],
  "colorLabel": null,
  "xLabel": "年度",
  "xTickFormat": "d",
  "yLabel": "電力需要（TWh）",
  "yGrid": true,
  "height": 300
}
```

特別高圧は2016年度の231.4TWhから2025年度の220.3TWhへ、9年で4.8%減りました。高圧は308.3TWhから291.1TWhへ減り、家庭を含む低圧は310.8TWhから310.3TWhへわずかに減っています。低圧だけが増えて他の2区分が減ったのは、収録期間では2019年度から2020年度にかけての一度だけです。特別高圧は229.9TWhから215.0TWhへ、高圧は302.8TWhから291.2TWhへ落ちる一方、低圧は303.4TWhから314.7TWhへ増えています。

特別高圧の全国の需要は、増減を繰り返しながら減っています。収録期間で最も多いのは2018年度の236.3TWh、最も少ないのは2020年度の215.0TWhで、そのあと2021年度に225.4TWhへ戻し、2023年度に217.8TWhまで下がったあと、2025年度は220.3TWhです。全国の需要が減るなかで、5県は2016年度から2023年度に需要を増やしました。

## 製造品出荷額等が増えた46都道府県のうち、36で特別高圧の需要は減った

製造業の規模を金額で表した統計に、製造品出荷額等があります。e-Statの[社会・人口統計体系](https://www.e-stat.go.jp/statistics/00200502)に収録された都道府県別の経済データ（`economic_base_by_prefecture_annual`）に、製造品出荷額等（`C3401`）として1975年から2023年まで入っています。[項目定義](https://www.e-stat.go.jp/koumoku/koumoku_teigi/C)によれば、単位は百万円、対象は従業者4人以上の事業所、集計期間は暦年（1〜12月）です。電力需要のほうは年度（4〜3月）なので、以下の比較は3か月ずれた期間を重ねています。

両方の値がある2016年から2023年について、都道府県ごとの変化率を散布図にしました。横軸が製造品出荷額等、縦軸が特別高圧の電力需要で、どちらも2016年からの変化率です。出荷額の2016年の値は[工業統計調査](https://www.meti.go.jp/statistics/tyo/kougyo/result-2.html)、2023年の値は[経済構造実態調査](https://www.stat.go.jp/data/kkj/gaiyo.html)によるもので、変化率にはこの調査の切り替えの影響も含まれます。

```spec
{
  "plot": [
    {
      "mark": "dot",
      "data": {
        "from": "divergence"
      },
      "x": "ship_pct",
      "y": "power_pct",
      "fill": "#3b82f6",
      "r": 5.1,
      "tip": true,
      "channels": {
        "pref_name": "prefecture"
      }
    }
  ],
  "xLabel": "製造品出荷額等の変化率（%）",
  "xGrid": true,
  "yLabel": "特別高圧の電力需要の変化率（%）",
  "yGrid": true,
  "height": 400
}
```

点のほとんどは右下にあります。製造品出荷額等は47都道府県のうち46で増えていますが、そのうち36では特別高圧の電力需要が減っています。両方が増えたのは10だけです。図では岐阜県が横軸に重なって見えますが、変化率が0.0%に丸まっているためで、減った36に含まれます。

出荷額の伸びが最も大きいのは大分県の+53.8%と愛媛県の+46.6%ですが、電力はそれぞれ16.4%、17.2%減っています。電力の減少率が最も大きいのは高知県の-37.4%で、高知県の出荷額は+15.2%増えています。電力の増加率が最も大きいのは岩手県の+58.8%で、出荷額の+31.7%を上回りました。最初の図の5県のうち、電力の伸びが出荷額を上回ったのは岩手県と長崎県の2県です。長崎県は出荷額の+6.4%に対して電力が+28.2%でした。

製造品出荷額等は名目の金額で、電力需要は物量です。金額は、生産した量が同じでも単価が変わると変化します。

熊本県の電力需要は、2024年以降の増加で2026年7月に最大になりました。製造品出荷額等の収録は2023年までなので、2023年末からの2年8か月の増加は、出荷額の統計にはまだ含まれていません。

## データの出典

本記事は経済産業省 資源エネルギー庁の[電力調査統計](https://www.enecho.meti.go.jp/statistics/electric_power/ep002/)から都道府県別電力需要実績（`power_demand_by_prefecture_monthly`）を、e-Statの[社会・人口統計体系](https://www.e-stat.go.jp/statistics/00200502)から都道府県別経済データ（`economic_base_by_prefecture_annual`）の製造品出荷額等（`C3401`）を、2026-12-14時点で集計しています。電力は2016年4月から2026年8月まで、製造品出荷額等は1975年から2023年までが収録範囲です。

Queriaは、資源エネルギー庁やe-Statをはじめとする官公庁のオープンデータを、列名・単位・文字コードを統一し、テーブルと列の説明を付けて公開しています。本記事で使った[都道府県別電力需要実績](/datasets/queria/enecho/electric_power/power_demand_by_prefecture_monthly)から自分の県の直近の推移を確認したり、[都道府県別経済データ](/datasets/queria/e_stat/social_demographic_statistics/economic_base_by_prefecture_annual)と比較したりできます。

```sql id=divergence
WITH e AS (SELECT prefecture, SUM(CASE WHEN fiscal_year = 2016 THEN extra_high_demand_mwh END) AS eh16, SUM(CASE WHEN fiscal_year = 2023 THEN extra_high_demand_mwh END) AS eh23 FROM enecho.electric_power.power_demand_by_prefecture_monthly WHERE fiscal_year IN (2016, 2023) GROUP BY prefecture), s AS (SELECT area_name, MAX(CASE WHEN year = 2016 THEN TRY_CAST(value AS DOUBLE) END) AS s16, MAX(CASE WHEN year = 2023 THEN TRY_CAST(value AS DOUBLE) END) AS s23 FROM e_stat.social_demographic_statistics.economic_base_by_prefecture_annual WHERE item_code = 'C3401' AND year IN (2016, 2023) AND area_name != '全国' AND TRY_CAST(value AS DOUBLE) IS NOT NULL GROUP BY area_name) SELECT e.prefecture, ROUND((s.s23 / s.s16 - 1) * 100, 1) AS ship_pct, ROUND((e.eh23 / e.eh16 - 1) * 100, 1) AS power_pct FROM e JOIN s ON e.prefecture = s.area_name ORDER BY e.prefecture
```

```sql id=counts
WITH e AS (SELECT prefecture, SUM(CASE WHEN fiscal_year = 2016 THEN extra_high_demand_mwh END) AS eh16, SUM(CASE WHEN fiscal_year = 2023 THEN extra_high_demand_mwh END) AS eh23 FROM enecho.electric_power.power_demand_by_prefecture_monthly WHERE fiscal_year IN (2016, 2023) GROUP BY prefecture), s AS (SELECT area_name, MAX(CASE WHEN year = 2016 THEN TRY_CAST(value AS DOUBLE) END) AS s16, MAX(CASE WHEN year = 2023 THEN TRY_CAST(value AS DOUBLE) END) AS s23 FROM e_stat.social_demographic_statistics.economic_base_by_prefecture_annual WHERE item_code = 'C3401' AND year IN (2016, 2023) AND area_name != '全国' AND TRY_CAST(value AS DOUBLE) IS NOT NULL GROUP BY area_name), j AS (SELECT e.prefecture, s.s16, s.s23, e.eh16, e.eh23 FROM e JOIN s ON e.prefecture = s.area_name) SELECT COUNT(*) AS prefs, SUM(CASE WHEN s23 > s16 THEN 1 ELSE 0 END) AS shipment_up, SUM(CASE WHEN s23 > s16 AND eh23 < eh16 THEN 1 ELSE 0 END) AS shipment_up_power_down, SUM(CASE WHEN s23 > s16 AND eh23 > eh16 THEN 1 ELSE 0 END) AS both_up, ROUND(MIN((eh23 / eh16 - 1) * 100), 1) AS power_min, ROUND(MAX((eh23 / eh16 - 1) * 100), 1) AS power_max FROM j
```

```sql id=coverage
SELECT MIN(year) AS first_year, MAX(year) AS last_year, COUNT(DISTINCT year) AS years FROM e_stat.social_demographic_statistics.economic_base_by_prefecture_annual WHERE item_code = 'C3401' AND area_name != '全国' AND TRY_CAST(value AS DOUBLE) IS NOT NULL
```

```sql id=national
SELECT fiscal_year, ROUND(SUM(extra_high_demand_mwh) / 1000000, 1) AS extra_high_twh, ROUND(SUM(high_demand_mwh) / 1000000, 1) AS high_twh, ROUND(SUM(low_demand_mwh) / 1000000, 1) AS low_twh FROM enecho.electric_power.power_demand_by_prefecture_monthly WHERE fiscal_year <= 2025 GROUP BY fiscal_year ORDER BY fiscal_year
```

```sql id=ramp
WITH r AS (SELECT prefecture, year, month, SUM(extra_high_demand_mwh) OVER (PARTITION BY prefecture ORDER BY year_month ROWS BETWEEN 11 PRECEDING AND CURRENT ROW) / 1000 AS eh12, ROW_NUMBER() OVER (PARTITION BY prefecture ORDER BY year_month) AS seq FROM enecho.electric_power.power_demand_by_prefecture_monthly WHERE prefecture IN ('岩手県', '熊本県', '長崎県', '鹿児島県', '三重県')) SELECT year + (month - 1) / 12.0 AS t, printf('%d年%d月', year, month) AS label, ROUND(MAX(CASE WHEN prefecture = '岩手県' THEN eh12 END), 0) AS iwate, ROUND(MAX(CASE WHEN prefecture = '熊本県' THEN eh12 END), 0) AS kumamoto, ROUND(MAX(CASE WHEN prefecture = '長崎県' THEN eh12 END), 0) AS nagasaki, ROUND(MAX(CASE WHEN prefecture = '鹿児島県' THEN eh12 END), 0) AS kagoshima, ROUND(MAX(CASE WHEN prefecture = '三重県' THEN eh12 END), 0) AS mie FROM r WHERE seq >= 12 GROUP BY t, label ORDER BY t
```

```sql id=kumamoto
WITH r AS (SELECT year, month, year_month, SUM(extra_high_demand_mwh) OVER (ORDER BY year_month ROWS BETWEEN 11 PRECEDING AND CURRENT ROW) / 1000 AS eh12 FROM enecho.electric_power.power_demand_by_prefecture_monthly WHERE prefecture = '熊本県'), b AS (SELECT MIN(eh12) AS lo23, MAX(eh12) AS hi23 FROM r WHERE year = 2023), l AS (SELECT year, month, eh12 FROM r ORDER BY year_month DESC LIMIT 1) SELECT ROUND(b.lo23) AS '2023年の最小(GWh)', ROUND(b.hi23) AS '2023年の最大(GWh)', printf('%d年%d月', l.year, l.month) AS '最新の月', ROUND(l.eh12) AS '最新(GWh)', (l.year - 2023) * 12 + l.month - 12 AS '2023年12月からの月数', ROUND((l.eh12 / b.lo23 - 1) * 100, 1) AS '2023年の最小からの増加(%)' FROM b, l
```
