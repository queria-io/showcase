---
format: 2
title: 地元で使う量より多くの太陽光の電気を送り出した市区町村は、2025年度に全国で70ありました
description: 資源エネルギー庁の市町村別データで、太陽光が系統に送り出した電気を地域の電力需要と比較しました。2025年度に需要を上回ったのは70市区町村で、全国の需要の0.80%のこの地域から、太陽光の電気の9.9%が送り出されています。
publishedAt: 2026-08-11
updatedAt: 2026-12-20
author:
  name: UD
  url: https://udus.dev
tags:
  - 再生可能エネルギー
  - 太陽光
  - 電力
datasets:
  - queria/enecho
  - queria/nlftp
sources:
  - title: 電力調査統計
    url: https://www.enecho.meti.go.jp/statistics/electric_power/ep002/
    publisher: 経済産業省 資源エネルギー庁
  - title: 国土数値情報 行政区域データ
    url: https://nlftp.mlit.go.jp/ksj/gml/datalist/KsjTmplt-N03-v3_1.html
    publisher: 国土交通省
agentHint: reverse_power_flow_by_municipality の風力（wind_mwh）とバイオマス（biomass_mwh）についても、市区町村ごとに power_demand_by_municipality の需要電力量と比べて、2025年度に需要を上回った市区町村を出して
socialAnnounce: |-
  市区町村ごとに、太陽光が系統に送り出した電気と地域の電力需要を並べました。

  2025年度に需要を上回ったのは70市区町村。70市区町村の合計では、6月に需要の1.99倍、1月に0.92倍です。
  Queriaは行政のオープンデータを業務で使える形に整えて公開しています。
---

2025年度に、太陽光の設備から系統へ送り出された電気が、その地域に供給された電気を上回った市区町村は70ありました。比率が最も高い福島県浪江町では、町に供給された電気の4.7倍です。70市区町村に供給された電気は全国の0.80%ですが、系統に流れ込んだ太陽光の電気の9.9%はここから出ています。

自治体で再生可能エネルギーの導入計画を担当する人は、地域の太陽光を設備容量（kW）で把握することが多いですが、容量からは、その設備が送り出している電気が地域で使っている電気に対してどれくらいかは分かりません。資源エネルギー庁の[電力調査統計](https://www.enecho.meti.go.jp/statistics/electric_power/ep002/)には、2022年度から市区町村別の統計表が2つ加わっています。ひとつは市区町村ごとに小売電気事業者が供給した需要電力量、もうひとつは市区町村ごとに発電設備から系統へ流れ出た電力量（逆潮流量）を電源別に分けたものです。どちらも月ごとで、単位はMWh（1,000kWh）なので、一方を他方で割って比率を計算できます。

## 比率が最も高い浪江町では、需要の4.7倍の太陽光の電気を送り出している

この記事では次の2つのテーブルを使います。

| テーブル                                     | 収録内容                                                                                                                                 |
| -------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------- |
| `power_demand_by_municipality_monthly`       | 市町村別需要電力量。特別高圧・高圧をまとめた列（`extra_high_and_high_demand_mwh`）、低圧（`low_demand_mwh`）、合計（`total_demand_mwh`） |
| `reverse_power_flow_by_municipality_monthly` | 市町村別逆潮流量。水力・火力・原子力・風力・地熱・太陽光・バイオマス・蓄電池・その他の電源別（太陽光は `solar_mwh`）                     |

どちらも市区町村×月の1行で、政令指定都市は市単位、東京都の特別区は区単位です。需要電力量の表にある1,746市区町村について、太陽光の逆潮流量（`solar_mwh`）を、同じ市区町村の需要電力量の合計（`total_demand_mwh`）で割った比率を計算します。

逆潮流量は系統に流れ込んだ電気だけを集計していて、屋根の上で発電してその場で使った分は含みません。需要電力量も小売電気事業者が供給した量なので、自家消費は含みません。この比率は、系統を通って出入りした電気どうしの比較です。

2025年度でこの比率を計算し、高いほうから20市区町村を並べたのが次の図です。破線が100%、つまり送り出した太陽光の電気と、その市区町村に供給された電気がちょうど同じ量になる線です。

```spec
{
  "plot": [
    {
      "mark": "barY",
      "data": {
        "from": "top"
      },
      "x": "muni",
      "y": "pct",
      "sort": {
        "x": "data"
      },
      "fill": "#f97316",
      "tip": true,
      "channels": {
        "area": "area"
      }
    },
    {
      "mark": "ruleY",
      "data": [
        {}
      ],
      "y": 100,
      "stroke": "#64748b",
      "strokeDasharray": "6,4"
    }
  ],
  "xLabel": "",
  "xTickRotate": -45,
  "yLabel": "太陽光の逆潮流量 ÷ 需要電力量（%）",
  "yGrid": true,
  "yZero": true,
  "height": 340
}
```

最も高いのは福島県浪江町の468.4%です。町に供給された電気の4.7倍にあたる量の太陽光の電気が、町内の設備から系統へ流れ出ています。2番目は岩手県軽米町の458.0%です。上位20には福島県から浪江町のほか富岡町（411.5%）・川内村（368.3%）・鮫川村（322.1%）・飯舘村（219.2%）・小野町（196.9%）が入り、同じ県の町村が6つを占めます。

比率が高い市区町村が、送り出している電気の量も多いとは限りません。上位20の太陽光逆潮流量は群馬県神流町の22,760MWhから岡山県美作市の451,464MWhまで、約20倍の差があります。比率は分母の需要が小さいときにも高くなるので、需要の小さい町村では、大きな発電設備が1つ加わるだけで比率が大きく上がると考えられます。

## 需要の0.80%の地域から、太陽光の9.9%が出ている

2025年度に比率が100%を超えたのは70市区町村です。この70市区町村に供給された電気は全国の0.80%ですが、系統に流れ込んだ太陽光の電気の9.9%はここから出ています。1,746市区町村を合計すると、太陽光の逆潮流量は97.4TWh、需要電力量は829.5TWhで、比率は11.7%です。

収録されているのは2022年度からの4年度分で、100%を超えた市区町村は56（2022年度）・58（2023年度）・63（2024年度）・70（2025年度）と毎年増えました。50%を超えた市区町村も148・174・183・195と増え、全国の比率は9.9%・11.0%・11.1%・11.7%と上がっています。

同じ比率を都道府県単位で計算しました。

```spec
{
  "map": [
    {
      "mark": "geo",
      "data": {
        "from": "pref"
      },
      "geometry": "geojson",
      "fill": "pct",
      "label": "pref",
      "name": "太陽光 ÷ 需要（%）"
    }
  ],
  "longitude": 137,
  "latitude": 36.5,
  "zoom": 4
}
```

高いのは福島県（33.2%）・鹿児島県（33.2%）・宮崎県（29.8%）・茨城県（29.4%）・栃木県（29.4%）です。低いのは東京都（0.8%）・神奈川県（2.0%）・大阪府（2.5%）で、上位と下位では40倍以上の差があります。

## 70市区町村の合計は6月に需要の1.99倍になり、12月と1月は需要を下回る

電気は発電と同時に使われるので、需給の関係は月ごとに確認する必要があります。100%を超えた70市区町村を合計して、月別の比率を全国と並べたのが次の図です。値が10倍以上違うので、縦軸は対数目盛にしています。線の傾きが同じなら、増え方・減り方も同じです。破線は先ほどと同じ100%の線です。

```spec
{
  "plot": [
    {
      "mark": "line",
      "data": {
        "from": "monthly"
      },
      "x": "label",
      "y": "pct_surplus",
      "stroke": {
        "sql": "'需要を上回った70市区町村'"
      },
      "tip": true
    },
    {
      "mark": "dot",
      "data": {
        "from": "monthly"
      },
      "x": "label",
      "y": "pct_surplus",
      "tip": true,
      "fill": {
        "sql": "'需要を上回った70市区町村'"
      }
    },
    {
      "mark": "line",
      "data": {
        "from": "monthly"
      },
      "x": "label",
      "y": "pct_all",
      "stroke": {
        "sql": "'全国'"
      },
      "tip": true
    },
    {
      "mark": "dot",
      "data": {
        "from": "monthly"
      },
      "x": "label",
      "y": "pct_all",
      "tip": true,
      "fill": {
        "sql": "'全国'"
      }
    },
    {
      "mark": "ruleY",
      "data": [
        {}
      ],
      "y": 100,
      "stroke": "#64748b",
      "strokeDasharray": "6,4"
    },
    {
      "legend": "color"
    }
  ],
  "colorDomain": [
    "需要を上回った70市区町村",
    "全国"
  ],
  "colorRange": [
    "#f97316",
    "#94a3b8"
  ],
  "colorLabel": null,
  "xLabel": "月（2025年度）",
  "yLabel": "太陽光の逆潮流量 ÷ 需要電力量（%）",
  "yGrid": true,
  "yScale": "log",
  "xScale": "point",
  "xDomain": [
    "4月",
    "5月",
    "6月",
    "7月",
    "8月",
    "9月",
    "10月",
    "11月",
    "12月",
    "1月",
    "2月",
    "3月"
  ],
  "height": 300
}
```

70市区町村の合計は5月に196.8%、6月に198.7%と需要の2倍近くになり、そこから下がって12月に99.5%、1月に92.3%になります。年度の合計では需要を上回っている地域でも、12月と1月は合計で需要を下回ります。全国の系列も形は同じで、5月の16.6%が最も高く、1月の7.6%が最も低くなります。

この上下は日射の強さだけでは説明できません。70市区町村が送り出した太陽光の電気は、8月が1,015,596MWhで5月の928,834MWhより9%多いのに、比率は196.8%から167.9%に下がります。分母の需要が5月の472,038MWhから8月の604,961MWhへ28%増えるためです。夏は送り出す電気が5月より多くても需要がそれ以上に増えるので比率が下がり、比率が最も高くなるのは、70市区町村の需要が年間で最も少ない5月・6月です。

## 業務での使い方

- 蓄電池や電気を使う設備の設置場所を検討するときに、候補の市区町村の比率を月ごとに計算すると、年間では需要を上回っていても冬に下回る地域を見分けられます。需要を上回った70市区町村の合計は、6月に需要の2倍近くになり、12月・1月には100%を下回りました。こうした地域では、発電した電気を時間や季節をずらして使う設備の効果が大きくなります
- 地域新電力や再エネの地産地消の計画で、地域の需要のうちどれだけを地域の太陽光で賄えているかを、推計ではなく公表統計の値で示せます。同じ表から月別の値も計算できるので、冬の不足も示せます
- 2022年度からの4年度分が同じ定義で集計されているので、自分の市区町村の比率が毎年度どう動いたかを同じ計算で追えます

## データの出典

本記事は経済産業省 資源エネルギー庁の[電力調査統計](https://www.enecho.meti.go.jp/statistics/electric_power/ep002/)から、市町村別需要電力量（`power_demand_by_municipality_monthly`）と市町村別逆潮流量（`reverse_power_flow_by_municipality_monthly`）を2026年12月20日時点で集計しています。収録範囲は2022年度から2025年度までの4年度分で、値はいずれも月ごとのMWhです。都道府県の地図は国土交通省の[国土数値情報 行政区域データ](https://nlftp.mlit.go.jp/ksj/gml/datalist/KsjTmplt-N03-v3_1.html)を使っています。

Queriaは、資源エネルギー庁や国土交通省のオープンデータを、列名・単位・文字コードを統一し、テーブルと列の説明を付けて公開しています。本記事で使った[市町村別逆潮流量](/datasets/queria/enecho/electric_power/reverse_power_flow_by_municipality_monthly)と[市町村別需要電力量](/datasets/queria/enecho/electric_power/power_demand_by_municipality_monthly)は同じ市区町村と月で結合できるので、自分の市区町村の比率を月ごとに計算できます。

```sql id=top
WITH r AS (SELECT prefecture, city_and_county, SUM(solar_mwh) AS solar FROM enecho.electric_power.reverse_power_flow_by_municipality_monthly WHERE fiscal_year = 2025 GROUP BY 1, 2), d AS (SELECT prefecture, city_and_county, SUM(total_demand_mwh) AS demand FROM enecho.electric_power.power_demand_by_municipality_monthly WHERE fiscal_year = 2025 GROUP BY 1, 2), j AS (SELECT d.city_and_county AS muni, d.prefecture || ' ' || d.city_and_county AS area, r.solar AS solar, d.demand AS demand, r.solar / d.demand * 100 AS pct, ROW_NUMBER() OVER (ORDER BY r.solar / d.demand DESC, d.city_and_county) AS rn FROM d JOIN r USING (prefecture, city_and_county) WHERE d.demand > 0) SELECT muni, area, ROUND(pct, 1) AS pct, ROUND(solar) AS solar_mwh, ROUND(demand) AS demand_mwh FROM j WHERE rn <= 20 ORDER BY rn
```

```sql id=share
WITH r AS (SELECT prefecture, city_and_county, SUM(solar_mwh) AS solar FROM enecho.electric_power.reverse_power_flow_by_municipality_monthly WHERE fiscal_year = 2025 GROUP BY 1, 2), d AS (SELECT prefecture, city_and_county, SUM(total_demand_mwh) AS demand FROM enecho.electric_power.power_demand_by_municipality_monthly WHERE fiscal_year = 2025 GROUP BY 1, 2), j AS (SELECT COALESCE(r.solar, 0) AS solar, d.demand AS demand FROM d LEFT JOIN r USING (prefecture, city_and_county)) SELECT COUNT(*) AS munis, COUNT(*) FILTER (WHERE solar > demand) AS over100, ROUND(SUM(solar) FILTER (WHERE solar > demand) / SUM(solar) * 100, 1) AS solar_share_pct, ROUND(SUM(demand) FILTER (WHERE solar > demand) / SUM(demand) * 100, 2) AS demand_share_pct, ROUND(SUM(solar) / 1000000, 1) AS solar_twh, ROUND(SUM(demand) / 1000000, 1) AS demand_twh FROM j
```

```sql id=yearly
WITH r AS (SELECT fiscal_year, prefecture, city_and_county, SUM(solar_mwh) AS solar FROM enecho.electric_power.reverse_power_flow_by_municipality_monthly GROUP BY 1, 2, 3), d AS (SELECT fiscal_year, prefecture, city_and_county, SUM(total_demand_mwh) AS demand FROM enecho.electric_power.power_demand_by_municipality_monthly GROUP BY 1, 2, 3), j AS (SELECT d.fiscal_year AS fiscal_year, COALESCE(r.solar, 0) AS solar, d.demand AS demand FROM d LEFT JOIN r USING (fiscal_year, prefecture, city_and_county) WHERE d.demand > 0) SELECT fiscal_year, COUNT(*) FILTER (WHERE solar > demand) AS over100, COUNT(*) FILTER (WHERE solar > demand * 0.5) AS over50, ROUND(SUM(solar) / SUM(demand) * 100, 1) AS national_pct FROM j GROUP BY 1 ORDER BY 1
```

```sql id=pref
WITH r AS (SELECT prefecture, SUM(solar_mwh) AS solar FROM enecho.electric_power.reverse_power_flow_by_municipality_monthly WHERE fiscal_year = 2025 GROUP BY 1), d AS (SELECT prefecture, SUM(total_demand_mwh) AS demand FROM enecho.electric_power.power_demand_by_municipality_monthly WHERE fiscal_year = 2025 GROUP BY 1) SELECT ST_AsGeoJSON(ST_Simplify(p.geometry, 0.01)) AS geojson, p.prefecture AS pref, ROUND(r.solar / d.demand * 100, 1) AS pct FROM nlftp.boundary.prefectures p JOIN r ON r.prefecture = p.prefecture JOIN d ON d.prefecture = p.prefecture ORDER BY p.prefecture
```

```sql id=monthly
WITH r AS (SELECT prefecture, city_and_county, month, SUM(solar_mwh) AS solar FROM enecho.electric_power.reverse_power_flow_by_municipality_monthly WHERE fiscal_year = 2025 GROUP BY 1, 2, 3), d AS (SELECT prefecture, city_and_county, month, SUM(total_demand_mwh) AS demand FROM enecho.electric_power.power_demand_by_municipality_monthly WHERE fiscal_year = 2025 GROUP BY 1, 2, 3), j AS (SELECT d.prefecture AS prefecture, d.city_and_county AS city_and_county, d.month AS month, COALESCE(r.solar, 0) AS solar, d.demand AS demand FROM d LEFT JOIN r USING (prefecture, city_and_county, month)), y AS (SELECT prefecture, city_and_county, TRUE AS surplus FROM j GROUP BY 1, 2 HAVING SUM(solar) > SUM(demand)) SELECT CASE WHEN j.month >= 4 THEN j.month - 3 ELSE j.month + 9 END AS seq, printf('%d月', j.month) AS label, ROUND(SUM(j.solar) FILTER (WHERE y.surplus) / SUM(j.demand) FILTER (WHERE y.surplus) * 100, 1) AS pct_surplus, ROUND(SUM(j.solar) / SUM(j.demand) * 100, 1) AS pct_all, ROUND(SUM(j.solar) FILTER (WHERE y.surplus)) AS solar_surplus_mwh, ROUND(SUM(j.demand) FILTER (WHERE y.surplus)) AS demand_surplus_mwh FROM j LEFT JOIN y USING (prefecture, city_and_county) GROUP BY 1, 2 ORDER BY 1
```
