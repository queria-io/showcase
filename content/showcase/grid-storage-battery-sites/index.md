---
format: 2
title: 送電網につながる蓄電池は3年4か月で12か所から198か所に増え、最大出力の5割は4つの道県にある
description: 経済産業省の電力調査統計から、送電網につながる蓄電池の箇所数と最大出力を都道府県別・月ごとに集計しました。2023年4月から2026年8月までに12か所から198か所へ増えました。最大出力の52.3%は鹿児島県・宮崎県・宮城県・北海道の4道県にあり、この割合は2026年4月の70.0%から下がっています。
ogDescription: 電力調査統計から蓄電池の箇所数と最大出力を都道府県別・月ごとに集計。2023年4月から2026年8月までに12か所から198か所へ増え、最大出力の5割は鹿児島県・宮崎県・宮城県・北海道にあります。
publishedAt: 2026-09-01
updatedAt: 2026-12-24
author:
  name: UD
  url: https://udus.dev
tags:
  - 蓄電池
  - 電力調査統計
  - 資源エネルギー庁
datasets:
  - queria/enecho
  - queria/nlftp
sources:
  - title: 電力調査統計
    url: https://www.enecho.meti.go.jp/statistics/electric_power/ep002/
    publisher: 資源エネルギー庁
  - title: 国土数値情報 行政区域データ
    url: https://nlftp.mlit.go.jp/ksj/gml/datalist/KsjTmplt-N03-v3_1.html
    publisher: 国土交通省
agentHint: 自分の県と隣接する県について、蓄電池の箇所数と最大出力を2023年4月から月ごとに並べて。1か所あたりの平均出力も出して
socialAnnounce: |-
  経済産業省の電力調査統計から、送電網につながる蓄電池を都道府県別に集計しました。

  2023年4月の12か所から、2026年8月には198か所に増えました。最大出力の52.3%は鹿児島県・宮崎県・宮城県・北海道にあります。この4道県の割合は2026年4月の70.0%から下がりました。滋賀県や山口県などで最大出力が増えたためです。
  Queriaは行政のオープンデータを業務で使える形に整えて公開しています。
---

送電網につながる蓄電池は、2023年4月の12か所・193,542kWから、2026年8月には198か所・2,082,131kWに増えました。箇所数は16.5倍、最大出力は約10.8倍です。2026年8月時点の最大出力の52.3%は、鹿児島県・宮崎県・宮城県・北海道の4道県にあります。この割合は2026年4月の70.0%から4か月で17.7ポイント下がりました。4道県の最大出力がほとんど変わらない間に、滋賀県・山口県・福島県などで最大出力が増えたためです。

ここで扱う蓄電池は、工場や住宅に付ける蓄電池ではなく、送電網に直接接続して、電気が余るときにためて足りないときに送り出す設備です。自治体の企業誘致や産業振興の窓口には、こうした施設を建てたいという相談が持ち込まれることがあり、窓口では用地の広さや周辺への影響を判断します。この記事では、[資源エネルギー庁の電力調査統計](https://www.enecho.meti.go.jp/statistics/electric_power/ep002/)を使い、送電網につながる蓄電池が全国のどこに何か所あり、1か所あたりどれくらいの出力なのかを、都道府県別・月ごとに集計しました。相談を受けた案件の規模を、全国の設備と比較するための材料になります。

## 蓄電池は、電力調査統計の「新エネルギー等」の内訳に箇所数と最大出力が載っている

電力調査統計は、電気事業者が毎月提出する報告をもとに、発電設備を電源の種類ごとに集計した統計です。報告の対象でない設備は含まれません。都道府県ごとに、その電源の発電所が何か所あるか（箇所数）と、それらを合わせた最大出力が何キロワットか（kW）が、月ごとに記録されています。蓄電池がこのテーブルに入っているのは、送電網に電気を送り出す設備だからです。

大きな区分は水力・火力・原子力・新エネルギー等・その他の5つで、蓄電池は「新エネルギー等」の内訳として風力・太陽光・地熱と並んでいます。次の表の6行のうち、太陽光・風力・蓄電池はこの内訳にあたるので、水力・火力・原子力と合計しても都道府県の発電所総数にはなりません。蓄電池の収録は2023年4月分から始まり、それより前の月には欄そのものがありません。

```sql id=table_1
SELECT '水力' AS '電源', SUM(hydro_plants) AS '箇所数', ROUND(SUM(hydro_capacity_kw)) AS '最大出力(kW)' FROM enecho.electric_power.power_plants_by_prefecture_monthly WHERE year_month = '202608' UNION ALL SELECT '火力', SUM(thermal_plants), ROUND(SUM(thermal_capacity_kw)) FROM enecho.electric_power.power_plants_by_prefecture_monthly WHERE year_month = '202608' UNION ALL SELECT '原子力', SUM(nuclear_plants), ROUND(SUM(nuclear_capacity_kw)) FROM enecho.electric_power.power_plants_by_prefecture_monthly WHERE year_month = '202608' UNION ALL SELECT '太陽光', SUM(solar_plants), ROUND(SUM(solar_capacity_kw)) FROM enecho.electric_power.power_plants_by_prefecture_monthly WHERE year_month = '202608' UNION ALL SELECT '風力', SUM(wind_plants), ROUND(SUM(wind_capacity_kw)) FROM enecho.electric_power.power_plants_by_prefecture_monthly WHERE year_month = '202608' UNION ALL SELECT '蓄電池', SUM(storage_battery_plants), ROUND(SUM(storage_battery_capacity_kw)) FROM enecho.electric_power.power_plants_by_prefecture_monthly WHERE year_month = '202608'
```

```spec
{
  "input": "table",
  "from": "table_1"
}
```

蓄電池は198か所・2,082,131kWです。箇所数では原子力の15か所より多く風力の405か所より少なく、最大出力は、この統計に載る太陽光19,092,238kWの10.9%にあたります。

## 3年4か月で12か所から198か所に増えた

蓄電池が収録され始めた2023年4月から2026年8月まで、全国の箇所数と最大出力を月ごとに並べます。上の図が箇所数、下の図が最大出力です。

```spec
{
  "vconcat": [
    {
      "plot": [
        {
          "mark": "axisX",
          "interval": 1
        },
        {
          "mark": "line",
          "data": {
            "from": "trend"
          },
          "x": "t",
          "y": "plants",
          "stroke": {
            "sql": "'箇所数'"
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
        "箇所数"
      ],
      "colorRange": [
        "#3b82f6"
      ],
      "colorLabel": null,
      "xLabel": "年",
      "xTickFormat": "d",
      "yLabel": "箇所数",
      "yGrid": true,
      "yZero": true,
      "height": 300
    },
    {
      "plot": [
        {
          "mark": "axisX",
          "interval": 1
        },
        {
          "mark": "line",
          "data": {
            "from": "trend"
          },
          "x": "t",
          "y": "mw",
          "stroke": {
            "sql": "'最大出力'"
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
        "最大出力"
      ],
      "colorRange": [
        "#f97316"
      ],
      "colorLabel": null,
      "xLabel": "年",
      "xTickFormat": "d",
      "yLabel": "最大出力（MW）",
      "yZero": true,
      "height": 300
    }
  ]
}
```

増加の大半は最後の1年に集まっています。箇所数は2025年8月の40か所から2026年8月の198か所へ、最大出力は389,190kWから2,082,131kWへ増えました。

箇所数と最大出力は同じようには増えていません。2025年8月から10月にかけて、箇所数は40か所から62か所へ22か所増え、最大出力は389,190kWから1,064,348kWへ2.7倍になっています。この2か月に増えた出力675,158kWのうち、459,223kWは宮崎県で記録された2か所の分です。宮崎県を除くと、増えた20か所の平均は10,797kWで、2025年8月時点の1か所あたり平均9,730kWと同じくらいです。最大出力が箇所数より大きく伸びたのは、宮崎県の大きな設備が加わったためです。2か所のうち158,928kWの1か所は、2026年4月分から宮崎県の記録に含まれなくなり、宮崎県は1か所・300,295kWになっています。

## 最大出力の52.3%は4つの道県にある

次に、2026年8月時点の最大出力を都道府県別に並べます。棒の右の数字は、その都道府県にある箇所数です。

```spec
{
  "plot": [
    {
      "mark": "barX",
      "data": {
        "from": "pref_capacity"
      },
      "x": "mw",
      "y": "prefecture",
      "sort": {
        "y": "data"
      },
      "fill": "#f97316",
      "tip": true,
      "channels": {
        "site_label": "site_label"
      }
    },
    {
      "mark": "text",
      "data": {
        "from": "pref_capacity"
      },
      "x": "mw",
      "y": "prefecture",
      "sort": {
        "y": "data"
      },
      "text": "site_label",
      "dx": 4,
      "textAnchor": "start"
    }
  ],
  "xLabel": "蓄電池の最大出力（MW）",
  "xGrid": true,
  "xZero": true,
  "yLabel": "都道府県",
  "yReverse": true,
  "marginRight": 50,
  "height": 780
}
```

上位は鹿児島県400,947kW（7か所）、宮崎県300,295kW（1か所）、宮城県223,150kW（9か所）、北海道164,342kW（8か所）です。この4道県で1,088,734kWとなり、全国の最大出力の52.3%を占めます。箇所数では4道県の合計は25か所で、全国198か所の12.6%です。5番目の滋賀県は146,077kW（5か所）で、北海道に近い出力です。

箇所数が同じ道県どうしでも、最大出力には大きな差があります。8か所あるのは北海道164,342kW・島根県18,728kW・熊本県14,834kW・兵庫県13,847kWの4つの道県で、北海道は兵庫県の11.9倍です。6か所ある県では、山口県109,771kWが群馬県8,426kWの13.0倍です。宮崎県は1か所だけで、最も箇所数の多い静岡県（15か所・37,277kW）の8.1倍の出力を持っています。

## 4道県の割合は、2026年4月の70.0%から8月の52.3%に下がった

全国の最大出力に占める4道県の割合を、月ごとに並べます。4道県は2026年8月時点の上位4つで固定しています。

```spec
{
  "plot": [
    {
      "mark": "axisX",
      "interval": 1
    },
    {
      "mark": "line",
      "data": {
        "from": "trend"
      },
      "x": "t",
      "y": "top4_capacity_pct",
      "stroke": "#f97316",
      "tip": true,
      "channels": {
        "名称": "label"
      }
    }
  ],
  "xLabel": "年",
  "xTickFormat": "d",
  "yLabel": "4道県の割合（%）",
  "yGrid": true,
  "yDomain": [
    0,
    100
  ],
  "marginTop": 36,
  "height": 300
}
```

4道県の割合は、2025年8月までは34.9〜52.3%でした。2025年8月の35.8%から10月に70.2%へ上がり、2026年4月までは66.9〜70.7%で推移していました。その後は毎月下がり、8月は52.3%です。4月から8月までの4か月で、4道県の最大出力は887kWしか増えていません。残る43都府県では527,129kW増えました。

```spec
{
  "input": "table",
  "from": "change_by_group"
}
```

2026年4月から8月までに増えた最大出力が大きい10県を並べます。

```spec
{
  "input": "table",
  "from": "recent_change"
}
```

最も増えたのは滋賀県の142,099kWで、このうち134,000kWは7月から8月の1か月に増えた分です。同じ月に和歌山県は2か所・96,000kWから1か所・48,000kWに減りました。電力調査統計の事業者別の記録では、滋賀県米原市の地名が付いた事業者の1か所が、7月の48,000kWから8月の134,000kWに変わっています。7月に和歌山県の分として記録された設備が、8月は滋賀県の分として記録され、出力も改められたと考えられます。滋賀県のこの134,000kWを除いて計算しても、8月の4道県の割合は55.9%で、4月の70.0%を下回ります。

## 1か所しかない12府県の最大出力は、40kWから300,295kWまで差がある

蓄電池が1か所だけの府県では、その1か所の最大出力がそのまま記録されているので、設備1つの規模を直接比較できます。横軸は目盛の幅が一定ではない対数目盛です。

```spec
{
  "plot": [
    {
      "mark": "dot",
      "data": {
        "from": "single_site"
      },
      "x": "kw",
      "y": "prefecture",
      "sort": {
        "y": "data"
      },
      "fill": "#7c3aed",
      "r": 6.2,
      "tip": true
    }
  ],
  "xLabel": "その1か所の最大出力（kW・対数目盛）",
  "xGrid": true,
  "xScale": "log",
  "xTicks": [
    100,
    1000,
    10000,
    100000
  ],
  "xTickFormat": ",d",
  "yLabel": "都道府県",
  "yGrid": true,
  "yReverse": true,
  "yScale": "point",
  "height": 340
}
```

最も大きいのは宮崎県の300,295kW、最も小さいのは山梨県の40kWです。山梨県の次に小さい京都府と大分県の1,960kWと比較しても、宮崎県は153倍の出力です。京都府・大分県・奈良県・秋田県・香川県の5府県は、1,960kWから1,998kWの間に集まっています。

宮崎県の300,295kWは、この統計に載る火力発電所498か所の1か所あたり平均305,207kWに近い出力です。ここでの出力は一度に出せる電力の大きさで、何時間流し続けられるか（蓄えられる電力量）はこの統計には記録されていません。

## 蓄電池がある都道府県は、9から42に増えた

都道府県ごとの箇所数を地図にしました。色が濃いほど箇所数の多い都道府県です。

```spec
{
  "map": [
    {
      "mark": "geo",
      "data": {
        "from": "pref_map"
      },
      "geometry": "geojson",
      "fill": "plants",
      "label": "prefecture",
      "name": "箇所数"
    }
  ],
  "longitude": 137.5,
  "latitude": 38,
  "zoom": 4
}
```

蓄電池が1か所以上あるのは42都道府県で、2023年4月の9都道府県から4.7倍に増えました。2026年8月時点で1か所もないのは、岩手県・神奈川県・富山県・福井県・高知県の5県です。

色の濃い都道府県は、北海道から九州まで分布しています。箇所数の上位3県は静岡県（15か所）・福岡県（14か所）・埼玉県（13か所）で、最大出力は25,081kWから94,487kWです。出力の上位4道県には入りません。箇所数が多い地域と、大きな設備がある地域は、一部しか重なりません。

## 業務でどう使うか

- 立地の相談を受けたとき、その案件の最大出力を全国の設備と比較できます。1か所しかない12府県のうち6府県は2,000kWに満たず、4府県が8,130kWから12,000kWの間、残る2県が48,000kW以上です。数万kW以上の案件は、1か所しかない府県の中では和歌山県・宮崎県と並ぶ規模です。1か所しかない府県のほかでは、滋賀県に134,000kWの蓄電池が1か所あります
- 自分の自治体が属する県と近隣の県について、箇所数と最大出力を同じ集計で並べられます。同じ箇所数でも出力が10倍以上違うことがあるので、近隣の状況は箇所数と出力を合わせて確認する必要があります
- 月ごとに記録されているので、庁内の説明資料を更新するときは、クエリの年月を変えて再実行すると新しい月の数字に差し替えられます

## データの出典

本記事は資源エネルギー庁の[電力調査統計](https://www.enecho.meti.go.jp/statistics/electric_power/ep002/)の都道府県別・電源種別の発電所数と最大出力を、2026年12月24日時点で集計しています。滋賀県の増加の確認には、同じ統計の事業者別の発電所数と最大出力も使いました。対象は蓄電池の収録が始まった2023年4月分から2026年8月分までで、数値は各月時点の記録です。

Queriaは、電力調査統計の電源種別ごとの箇所数と最大出力を列にし、都道府県の境界データと結合できる形で、テーブルと列の説明をつけて公開しています。本記事で使った[都道府県別の発電所数・最大出力テーブル](/datasets/queria/enecho/electric_power/power_plants_by_prefecture_monthly)から、自分の自治体が属する県の推移を確認したり、近隣の県と比較したりできます。

```sql id=trend
SELECT CAST(year AS DOUBLE) + CAST(month - 1 AS DOUBLE) / 12 AS t, printf('%d年%d月', year, month) AS label, CAST(SUM(COALESCE(storage_battery_plants, 0)) AS INTEGER) AS plants, CAST(SUM(COALESCE(storage_battery_capacity_kw, 0)) AS DOUBLE) / 1000 AS mw, CAST(COUNT(*) FILTER (WHERE storage_battery_plants != 0) AS INTEGER) AS prefs_with_sites, ROUND(CAST(100 AS DOUBLE) * SUM(storage_battery_capacity_kw) FILTER (WHERE prefecture IN ('鹿児島県', '宮崎県', '宮城県', '北海道')) / SUM(storage_battery_capacity_kw), 1) AS top4_capacity_pct FROM enecho.electric_power.power_plants_by_prefecture_monthly WHERE year_month BETWEEN '202304' AND '202608' GROUP BY t, label ORDER BY t
```

```sql id=concentration
WITH latest AS (SELECT prefecture, COALESCE(storage_battery_plants, 0) AS n, CAST(COALESCE(storage_battery_capacity_kw, 0) AS DOUBLE) AS kw FROM enecho.electric_power.power_plants_by_prefecture_monthly WHERE year_month = '202608'), r AS (SELECT prefecture, n, kw, ROW_NUMBER() OVER (ORDER BY kw DESC, prefecture) AS rn FROM latest) SELECT CAST(COUNT(*) FILTER (WHERE n != 0) AS INTEGER) AS prefs_with_sites, CAST(COUNT(*) FILTER (WHERE n = 0 AND kw != 0) AS INTEGER) AS prefs_capacity_only, CAST(COUNT(*) FILTER (WHERE n = 0 AND kw = 0) AS INTEGER) AS prefs_none, CAST(SUM(n) AS INTEGER) AS total_plants, ROUND(SUM(kw), 0) AS total_kw, CAST(SUM(n) FILTER (WHERE rn BETWEEN 1 AND 4) AS INTEGER) AS top4_plants, ROUND(SUM(kw) FILTER (WHERE rn BETWEEN 1 AND 4), 0) AS top4_kw, ROUND(CAST(100 AS DOUBLE) * SUM(kw) FILTER (WHERE rn BETWEEN 1 AND 4) / SUM(kw), 1) AS top4_capacity_pct, ROUND(CAST(100 AS DOUBLE) * SUM(n) FILTER (WHERE rn BETWEEN 1 AND 4) / SUM(n), 1) AS top4_plants_pct FROM r
```

```sql id=pref_capacity
SELECT prefecture, CAST(storage_battery_plants AS INTEGER) AS plants, CAST(storage_battery_capacity_kw AS DOUBLE) / 1000 AS mw, CAST(storage_battery_plants AS VARCHAR) || 'か所' AS site_label FROM enecho.electric_power.power_plants_by_prefecture_monthly WHERE year_month = '202608' AND storage_battery_plants != 0 ORDER BY mw ASC
```

```sql id=single_site
SELECT prefecture, CAST(storage_battery_capacity_kw AS DOUBLE) AS kw FROM enecho.electric_power.power_plants_by_prefecture_monthly WHERE year_month = '202608' AND storage_battery_plants = 1 ORDER BY kw ASC
```

```sql id=pref_map
SELECT ST_AsGeoJSON(ST_Simplify(b.geometry, 0.01)) AS geojson, CAST(p.storage_battery_plants AS INTEGER) AS plants, b.prefecture AS prefecture FROM nlftp.boundary.prefectures b JOIN enecho.electric_power.power_plants_by_prefecture_monthly p ON b.prefecture = p.prefecture WHERE p.year_month = '202608' AND p.storage_battery_plants != 0
```

```sql id=change_by_group
SELECT CASE WHEN prefecture IN ('鹿児島県', '宮崎県', '宮城県', '北海道') THEN '4道県' ELSE '残る43都府県' END AS "地域", CAST(SUM(storage_battery_capacity_kw) FILTER (WHERE year_month = '202604') AS DOUBLE) AS "最大出力kW（2026年4月）", CAST(SUM(storage_battery_capacity_kw) FILTER (WHERE year_month = '202608') AS DOUBLE) AS "最大出力kW（2026年8月）", CAST(SUM(CASE WHEN year_month = '202608' THEN storage_battery_capacity_kw ELSE -storage_battery_capacity_kw END) AS DOUBLE) AS "増減kW" FROM enecho.electric_power.power_plants_by_prefecture_monthly WHERE year_month IN ('202604', '202608') GROUP BY "地域" ORDER BY "地域"
```

```sql id=recent_change
SELECT a.prefecture AS "都道府県", CAST(b.storage_battery_plants AS INTEGER) AS "4月の箇所数", CAST(a.storage_battery_plants AS INTEGER) AS "8月の箇所数", CAST(b.storage_battery_capacity_kw AS DOUBLE) AS "4月の出力kW", CAST(a.storage_battery_capacity_kw AS DOUBLE) AS "8月の出力kW", CAST(a.storage_battery_capacity_kw - b.storage_battery_capacity_kw AS DOUBLE) AS "増減kW" FROM enecho.electric_power.power_plants_by_prefecture_monthly a JOIN enecho.electric_power.power_plants_by_prefecture_monthly b ON a.prefecture = b.prefecture WHERE a.year_month = '202608' AND b.year_month = '202604' ORDER BY "増減kW" DESC LIMIT 10
```

```sql id=july_to_august
SELECT prefecture, year_month, CAST(storage_battery_plants AS INTEGER) AS plants, CAST(storage_battery_capacity_kw AS DOUBLE) AS kw FROM enecho.electric_power.power_plants_by_prefecture_monthly WHERE prefecture IN ('滋賀県', '和歌山県') AND year_month IN ('202607', '202608') ORDER BY prefecture, year_month
```

```sql id=miyazaki_2025
SELECT year_month, CAST(SUM(storage_battery_plants) FILTER (WHERE prefecture = '宮崎県') AS INTEGER) AS miyazaki_plants, CAST(SUM(storage_battery_capacity_kw) FILTER (WHERE prefecture = '宮崎県') AS DOUBLE) AS miyazaki_kw, CAST(SUM(storage_battery_plants) FILTER (WHERE prefecture != '宮崎県') AS INTEGER) AS other_plants, CAST(SUM(storage_battery_capacity_kw) FILTER (WHERE prefecture != '宮崎県') AS DOUBLE) AS other_kw FROM enecho.electric_power.power_plants_by_prefecture_monthly WHERE year_month IN ('202508', '202510', '202603', '202604') GROUP BY year_month ORDER BY year_month
```

```sql id=operator_134mw
SELECT operator_name, year_month, CAST(storage_battery_plants AS INTEGER) AS plants, CAST(storage_battery_capacity_kw AS DOUBLE) AS kw FROM enecho.electric_power.power_plants_by_operator_monthly WHERE operator_name = '米原湖東蓄電所合同会社' AND year_month IN ('202607', '202608') ORDER BY year_month
```

```sql id=share_without_shiga_addition
SELECT ROUND(CAST(100 AS DOUBLE) * SUM(storage_battery_capacity_kw) FILTER (WHERE prefecture IN ('鹿児島県', '宮崎県', '宮城県', '北海道')) / (SUM(storage_battery_capacity_kw) - 134000), 1) AS top4_capacity_pct FROM enecho.electric_power.power_plants_by_prefecture_monthly WHERE year_month = '202608'
```
