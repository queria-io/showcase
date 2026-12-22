---
format: 2
title: 受け取る量より多くの電気を送り出す市区町村は416あり、うち165は水力の送り出しが最も多い
description: 市区町村ごとに送電網へ流した電力量と受け取った電力量を比較しました。2025年度に送り出しが上回ったのは1,741のうち416です。送り出す量が最も多い電源で分類すると、水力が165市区町村、火力が103、太陽光が65です。
ogDescription: 市区町村ごとに送電網へ流した電力量と受け取った電力量を比較しました。2025年度に送り出しが上回ったのは1,741のうち416です。
publishedAt: 2026-08-27
updatedAt: 2026-12-22
author:
  name: UD
  url: https://udus.dev
tags:
  - 電力
  - 再生可能エネルギー
  - 市区町村
  - 脱炭素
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
agentHint: 自分の市区町村について、2022年度から2025年度までの需要電力量と電源別の逆潮流量を月ごとに出して。水力・風力・太陽光それぞれが需要の何%にあたるかも比べて
socialAnnounce: |-
  市区町村ごとに、送電網へ流した電気と受け取った電気の量を比較しました。

  2025年度に送り出しが上回ったのは1,741のうち416。このうち165市区町村では、送り出した電気の中で水力が最も多くなっています。
  Queriaは行政のオープンデータを業務で使える形に整えて公開しています。
---

2025年度に、送電網へ送り出した電力量が受け取った電力量を上回った市区町村は、1,741のうち416（23.9%）でした。416を最も多く送り出している電源で分類すると、水力が165市区町村で最も多く、火力が103、太陽光が65です。送り出しが上回る市区町村は、2022年度の373から2025年度までに43増えました。

自治体は[地方公共団体実行計画（区域施策編）](https://www.env.go.jp/policy/local_keikaku/)を作るときに、区域内の再生可能エネルギーの導入量を目標として書きます。その検討に使えるのが、資源エネルギー庁の[電力調査統計](https://www.enecho.meti.go.jp/statistics/electric_power/ep002/)に2022年度から収録されている、市区町村ごとの月別の需要電力量と逆潮流量です。この2つを同じ市区町村で並べると、その町が送電網から受け取った電力量と、送電網へ送り出した電力量を比較できます。

## 送り出しが受け取りを上回る市区町村は、1,741のうち416

使うのは2つのテーブルです。需要電力量（`power_demand_by_municipality_monthly`）は、小売電気事業者がその市区町村の需要家へ供給した電力量で、単位はMWhです。逆潮流量（`reverse_power_flow_by_municipality_monthly`）は、その市区町村にある発電設備から送電網へ流れ出た電力量で、水力・火力・原子力・風力・地熱・太陽光・バイオマス・蓄電池・その他の電源別に分かれています。発電した場所でそのまま消費される自家消費分は、どちらの値にも含まれず、ここで比較するのは送電網を通った電力量だけです。

収録は2022年4月から2026年3月までの48か月分、1,747市区町村です。政令指定都市は市単位、東京都特別区は区単位で、以下では需要電力量に値のある1,741市区町村を対象にします。

2025年度の全国合計では、需要電力量が829.5TWh、逆潮流量が881.7TWhで、逆潮流量は需要の106.3%です。全国ではほぼ同じ量が送電網を出入りしていますが、市区町村ごとには大きく異なります。1,741のうち416で、年間の逆潮流量が需要電力量を上回りました。全体の23.9%です。

この416を、その町で最も多く送り出している電源で分類しました。分類には上の9電源すべてを使い、最も量の多い1つをその町の電源としています。

```spec
{
  "plot": [
    {
      "mark": "barX",
      "data": {
        "from": "by_source"
      },
      "x": "towns",
      "y": "lead_src",
      "sort": {
        "y": "data"
      },
      "fill": "#22c55e",
      "tip": true
    },
    {
      "mark": "text",
      "data": {
        "from": "by_source"
      },
      "x": "towns",
      "y": "lead_src",
      "sort": {
        "y": "data"
      },
      "text": "towns",
      "dx": 4,
      "textAnchor": "start"
    }
  ],
  "xLabel": "市区町村数",
  "xGrid": true,
  "xZero": true,
  "yLabel": "最大の電源",
  "yReverse": true,
  "height": 240
}
```

最も多いのは水力の165市区町村で、416の4割です。2番目は火力の103で、太陽光は65で3番目です。以下、風力が47、バイオマスが22、原子力が8、地熱が6と続きます。水力・太陽光・風力・バイオマス・地熱を合わせた305市区町村、416の73.3%は、再生可能エネルギーが最大の電源です。

送り出しの規模には大きな差があります。比率が最も高いのは福井県高浜町で、逆潮流量が需要の30,518%、つまり305倍です。福井県おおい町（28,917%）、北海道厚真町（25,230%）、熊本県苓北町（23,936%）が続き、上位10市区町村のうち9つは原子力または火力が最大の電源です。平均はこれらの大きな値の影響を受けるので、以下では中央値で比較します。中央値は火力が326.8%、水力が279.9%、風力が237.6%、太陽光が149.8%で、太陽光は7つの電源の中で最も低い値です。

416のうち47市区町村は、比率が100%から110%の範囲にあります。このうち25は火力が最大の電源で、東京都大島町・八丈町、沖縄県宮古島市、長崎県対馬市など、すべて本土の送電網とつながっていない島の市町村です。島内の発電所が島内の需要に供給する独立した系統なので、これらの町は域外へ電気を供給しているわけではありません。

## 送り出しが上回る市区町村は2022年度から43増え、太陽光の増加は5にとどまる

2022年度から2025年度までの4年度分を年度ごとに集計すると、送り出しが上回る市区町村は毎年増えています。

```sql id=trend
WITH d AS (SELECT fiscal_year, prefecture_code, city_and_county, SUM(total_demand_mwh) AS demand FROM enecho.electric_power.power_demand_by_municipality_monthly GROUP BY 1, 2, 3), r AS (SELECT fiscal_year, prefecture_code, city_and_county, SUM(total_mwh) AS rev, SUM(solar_mwh) AS solar, SUM(wind_mwh) AS wind, SUM(hydro_mwh) AS hydro, SUM(thermal_mwh) AS thermal, SUM(biomass_mwh) AS bio, SUM(geothermal_mwh) AS geo, SUM(nuclear_mwh) AS nuc, SUM(storage_battery_mwh) AS batt, SUM(other_mwh) AS oth FROM enecho.electric_power.reverse_power_flow_by_municipality_monthly GROUP BY 1, 2, 3) SELECT d.fiscal_year, count(*) AS total_towns, count(*) FILTER (WHERE r.rev > d.demand) AS over_towns, count(*) FILTER (WHERE r.rev > d.demand AND greatest(r.solar, r.wind, r.hydro, r.bio, r.geo) > greatest(r.thermal, r.nuc, r.batt, r.oth)) AS renewable_towns FROM d JOIN r USING (fiscal_year, prefecture_code, city_and_county) WHERE d.demand > 0 GROUP BY d.fiscal_year ORDER BY d.fiscal_year
```

```sql id=trend_v
SELECT *, CASE "__series" WHEN 'over_towns' THEN 0 WHEN 'renewable_towns' THEN 1 ELSE -1 END AS "__order" FROM (SELECT *, CASE "__series" WHEN 'over_towns' THEN '送り出しが上回る市区町村' WHEN 'renewable_towns' THEN 'うち再生可能エネルギーが最大の電源' END AS "__name" FROM (SELECT * FROM (UNPIVOT (SELECT * FROM "trend") ON "over_towns", "renewable_towns" INTO NAME "__series" VALUE "__value")))
```

```sql id=trend_v_2
SELECT * FROM (SELECT *, "__value" AS "__text" FROM (SELECT *, CASE "__series" WHEN 'over_towns' THEN 0 WHEN 'renewable_towns' THEN 1 ELSE -1 END AS "__order" FROM (SELECT *, CASE "__series" WHEN 'over_towns' THEN '送り出しが上回る市区町村' WHEN 'renewable_towns' THEN 'うち再生可能エネルギーが最大の電源' END AS "__name" FROM (SELECT * FROM (UNPIVOT (SELECT * FROM "trend") ON "over_towns", "renewable_towns" INTO NAME "__series" VALUE "__value"))))) WHERE ("__text" IS NOT NULL AND coalesce(NOT isnan(TRY_CAST("__text" AS DOUBLE)), TRUE))
```

```spec
{
  "plot": [
    {
      "mark": "barY",
      "data": {
        "from": "trend_v"
      },
      "x": "__name",
      "y": "__value",
      "sort": {
        "fx": "data"
      },
      "fill": "__name",
      "order": [
        "送り出しが上回る市区町村",
        "うち再生可能エネルギーが最大の電源"
      ],
      "fx": "fiscal_year",
      "tip": true
    },
    {
      "mark": "text",
      "data": {
        "from": "trend_v_2"
      },
      "x": "__name",
      "y": "__value",
      "sort": {
        "fx": "data"
      },
      "text": "__text",
      "fx": "fiscal_year",
      "dx": 0,
      "dy": -4,
      "textAnchor": "middle",
      "lineAnchor": "bottom"
    },
    {
      "legend": "color"
    }
  ],
  "colorDomain": [
    "送り出しが上回る市区町村",
    "うち再生可能エネルギーが最大の電源"
  ],
  "colorRange": [
    "#3b82f6",
    "#86efac"
  ],
  "colorLabel": null,
  "xAxis": null,
  "xDomain": [
    "送り出しが上回る市区町村",
    "うち再生可能エネルギーが最大の電源"
  ],
  "xLabel": "年度",
  "yLabel": "市区町村数",
  "yGrid": true,
  "yZero": true,
  "fxLabel": "年度",
  "height": 260
}
```

2022年度は373、2023年度は403、2024年度は410、2025年度は416でした。対象の1,741市区町村は4年度とも同じです。再生可能エネルギーが最大の電源の市区町村は257から305へ48増えました。

2022年度から増えた43を最大の電源別に分けると、水力が15（150から165）、バイオマスが15（7から22）、風力が13（34から47）、太陽光が5（60から65）の増加で、火力は7（110から103）の減少です。残りは原子力の3の増加と、その他の1の減少です。バイオマスは2022年度の3倍になりました。

送り出しが上回る市区町村には、2024年度から2025年度にかけて入れ替わりがありました。2025年度には22市区町村が新たに上回り、2024年度に上回っていた16市区町村が需要を下回りました。下回った16のうち10は、2024年度に水力が最大の電源だった市区町村です。

## 送り出しが上回る市区町村は北海道の59が最も多く、割合は宮崎県の46.2%が最も高い

416市区町村の分布を都道府県別に地図にしました。色が濃いほど、その都道府県で送り出しが上回る市区町村が多いことを表します。

```spec
{
  "map": [
    {
      "mark": "geo",
      "data": {
        "from": "pref_map"
      },
      "geometry": "geojson",
      "fill": "over_towns",
      "label": "prefecture",
      "name": "市区町村数"
    }
  ],
  "longitude": 137,
  "latitude": 36.5,
  "zoom": 4
}
```

最も多いのは北海道の59市区町村で、福島県27、長野県23、鹿児島県17、高知県14と続きます。北海道と長野県はもともと市区町村の数が多い道県です。市区町村の数に占める割合では、宮崎県の46.2%（26のうち12）と福島県の45.8%（59のうち27）が高くなります。埼玉県と滋賀県はどちらも0で、県内のすべての市区町村が受け取る側です。

## 需要に対する送り出しの比率が下がる季節は、水力と太陽光は冬、風力は夏

最大の電源が水力の165市区町村、風力の47市区町村、太陽光の65市区町村について、それぞれのグループの合計で月ごとの比率を出しました。100%の線は、そのグループ全体で送り出しと受け取りが同じになる水準です。

```spec
{
  "plot": [
    {
      "mark": "line",
      "data": {
        "from": "monthly"
      },
      "x": "label",
      "y": "hydro_ratio",
      "stroke": {
        "sql": "'水力の165市区町村'"
      },
      "tip": true
    },
    {
      "mark": "dot",
      "data": {
        "from": "monthly"
      },
      "x": "label",
      "y": "hydro_ratio",
      "tip": true,
      "fill": {
        "sql": "'水力の165市区町村'"
      }
    },
    {
      "mark": "line",
      "data": {
        "from": "monthly"
      },
      "x": "label",
      "y": "wind_ratio",
      "stroke": {
        "sql": "'風力の47市区町村'"
      },
      "tip": true
    },
    {
      "mark": "dot",
      "data": {
        "from": "monthly"
      },
      "x": "label",
      "y": "wind_ratio",
      "tip": true,
      "fill": {
        "sql": "'風力の47市区町村'"
      }
    },
    {
      "mark": "line",
      "data": {
        "from": "monthly"
      },
      "x": "label",
      "y": "solar_ratio",
      "stroke": {
        "sql": "'太陽光の65市区町村'"
      },
      "tip": true
    },
    {
      "mark": "dot",
      "data": {
        "from": "monthly"
      },
      "x": "label",
      "y": "solar_ratio",
      "tip": true,
      "fill": {
        "sql": "'太陽光の65市区町村'"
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
    "水力の165市区町村",
    "風力の47市区町村",
    "太陽光の65市区町村"
  ],
  "colorRange": [
    "#22c55e",
    "#3b82f6",
    "#f97316"
  ],
  "colorLabel": null,
  "xLabel": "月（2025年度）",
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
  "yLabel": "逆潮流量 ÷ 需要電力量（%）",
  "yGrid": true,
  "yZero": true,
  "height": 300
}
```

3つのグループは、比率が高い月と低い月が異なります。水力の町は5月の470.57%が最も高く、2月の189.15%が最も低く、春から初夏にかけて高く、冬に下がります。風力の町は12月の344.22%が最も高く、8月の159.75%が最も低くなっています。太陽光の町は5月の211.55%が最も高く、1月の105.66%が最も低くなっています。風力の町が最も低い8月に、太陽光の町は174.32%、水力の町は291.76%です。

比率は、送り出す量が減る月だけでなく、需要が増える月にも下がります。水力の町が1月に送り出した電力量は4,101GWhで11月の3,640GWhより多いのに、比率は1月の199.21%が11月の229.85%を下回ります。1月は需要が2,058GWhと年間で最も多いためです。

グループの合計ではどの月も100%を上回りますが、市区町村ごとには受け取る側になる月があります。1月に送り出しが需要を下回るのは、太陽光の65市区町村のうち30、水力の165市区町村のうち51、風力の47市区町村のうち1です。風力で下回る市区町村が最も多いのは8月の13です。年度のうち1か月でも下回る市区町村は、太陽光で35、水力で80、風力で17あります。

区域内の再エネ導入量を設備容量で合計しても、この季節による違いは分かりません。年間の合計で送り出しが上回っていても、比率が下がる季節は主な電源によって傾向が異なります。地域新電力のように区域内の電源から区域内へ供給する仕組みを検討するときは、比率が下がる季節にどこから電気を調達するかを決める必要があります。

## 業務での使い方

- 自分の自治体が送り出す側か受け取る側かを、実際に送電網を流れた電力量で確認する。区域施策編で再エネ導入量の目標を立てるときの基礎になります
- 区域内で最も多く送り出している電源を特定し、需要に対する送り出しの比率が下がる季節を月別に確認する。グループの合計では太陽光と水力は冬、風力は夏に下がりますが、下がる月は市区町村ごとに異なります
- 隣接する市区町村の月別の値と並べて、比率が下がる季節が互いに異なるかを確認する。季節が異なる市区町村は、地域新電力が不足する月の電気を調達する相手の候補になります

## データの出典

本記事は資源エネルギー庁[電力調査統計](https://www.enecho.meti.go.jp/statistics/electric_power/ep002/)の統計表6-(1)「市町村別需要電力量」と6-(2)「市町村別逆潮流量」を、2026年12月22日時点で集計しています。収録期間は2022年4月から2026年3月までの48か月で、年度は4月始まりです。数値の単位はMWhです。都道府県の地図は国土交通省の[国土数値情報 行政区域データ](https://nlftp.mlit.go.jp/ksj/gml/datalist/KsjTmplt-N03-v3_1.html)を使っています。

Queriaは、資源エネルギー庁や国土交通省のオープンデータを、列名・単位・文字コードを統一し、テーブルの構成や集計の単位をメタデータとして付けて公開しています。本記事で使った[市町村別逆潮流量テーブル](/datasets/queria/enecho/electric_power/reverse_power_flow_by_municipality_monthly)と[市町村別需要電力量テーブル](/datasets/queria/enecho/electric_power/power_demand_by_municipality_monthly)から、担当する市区町村の月別の実績を確認できます。

```sql id=by_source
WITH d AS (SELECT prefecture_code, prefecture, city_and_county, SUM(total_demand_mwh) AS demand FROM enecho.electric_power.power_demand_by_municipality_monthly WHERE fiscal_year = 2025 GROUP BY 1, 2, 3), r AS (SELECT prefecture_code, city_and_county, SUM(total_mwh) AS rev, SUM(solar_mwh) AS solar, SUM(wind_mwh) AS wind, SUM(hydro_mwh) AS hydro, SUM(thermal_mwh) AS thermal, SUM(biomass_mwh) AS bio, SUM(geothermal_mwh) AS geo, SUM(nuclear_mwh) AS nuc, SUM(storage_battery_mwh) AS batt, SUM(other_mwh) AS oth FROM enecho.electric_power.reverse_power_flow_by_municipality_monthly WHERE fiscal_year = 2025 GROUP BY 1, 2), j AS (SELECT r.rev / d.demand * 100 AS ratio, CASE greatest(r.solar, r.wind, r.hydro, r.thermal, r.bio, r.geo, r.nuc, r.batt, r.oth) WHEN r.hydro THEN '水力' WHEN r.thermal THEN '火力' WHEN r.solar THEN '太陽光' WHEN r.wind THEN '風力' WHEN r.bio THEN 'バイオマス' WHEN r.nuc THEN '原子力' WHEN r.geo THEN '地熱' END AS lead_src FROM d JOIN r USING (prefecture_code, city_and_county) WHERE d.demand > 0 AND r.rev > d.demand) SELECT lead_src, count(*) AS towns, CAST(round(median(ratio), 1) AS DOUBLE) AS median_ratio FROM j GROUP BY lead_src ORDER BY towns, lead_src
```

```sql id=pref_map
WITH d AS (SELECT prefecture_code, prefecture, city_and_county, SUM(total_demand_mwh) AS demand FROM enecho.electric_power.power_demand_by_municipality_monthly WHERE fiscal_year = 2025 GROUP BY 1, 2, 3), r AS (SELECT prefecture_code, city_and_county, SUM(total_mwh) AS rev FROM enecho.electric_power.reverse_power_flow_by_municipality_monthly WHERE fiscal_year = 2025 GROUP BY 1, 2), p AS (SELECT d.prefecture, count(*) AS towns, count(*) FILTER (WHERE r.rev > d.demand) AS over_towns FROM d JOIN r USING (prefecture_code, city_and_county) WHERE d.demand > 0 GROUP BY d.prefecture) SELECT ST_AsGeoJSON(ST_Simplify(b.geometry, 0.01)) AS geojson, p.over_towns, p.towns, p.prefecture FROM nlftp.boundary.prefectures b JOIN p ON b.prefecture = p.prefecture ORDER BY p.over_towns DESC, p.prefecture
```

```sql id=monthly
WITH dm AS (SELECT prefecture_code, city_and_county, month, SUM(total_demand_mwh) AS demand FROM enecho.electric_power.power_demand_by_municipality_monthly WHERE fiscal_year = 2025 GROUP BY 1, 2, 3), rm AS (SELECT prefecture_code, city_and_county, month, SUM(total_mwh) AS rev FROM enecho.electric_power.reverse_power_flow_by_municipality_monthly WHERE fiscal_year = 2025 GROUP BY 1, 2, 3), dy AS (SELECT prefecture_code, city_and_county, SUM(demand) AS demand FROM dm GROUP BY 1, 2), ry AS (SELECT prefecture_code, city_and_county, SUM(total_mwh) AS rev, SUM(solar_mwh) AS solar, SUM(wind_mwh) AS wind, SUM(hydro_mwh) AS hydro, SUM(thermal_mwh) AS thermal, SUM(biomass_mwh) AS bio, SUM(geothermal_mwh) AS geo, SUM(nuclear_mwh) AS nuc, SUM(storage_battery_mwh) AS batt, SUM(other_mwh) AS oth FROM enecho.electric_power.reverse_power_flow_by_municipality_monthly WHERE fiscal_year = 2025 GROUP BY 1, 2), lead AS (SELECT dy.prefecture_code, dy.city_and_county, CASE greatest(ry.solar, ry.wind, ry.hydro, ry.thermal, ry.bio, ry.geo, ry.nuc, ry.batt, ry.oth) WHEN ry.hydro THEN '水力' WHEN ry.thermal THEN '火力' WHEN ry.solar THEN '太陽光' WHEN ry.wind THEN '風力' ELSE 'その他' END AS lead_src FROM dy JOIN ry USING (prefecture_code, city_and_county) WHERE dy.demand > 0 AND ry.rev > dy.demand) SELECT (dm.month + 8) % 12 + 1 AS fy_month, dm.month || '月' AS label, CAST(round(SUM(rm.rev) FILTER (WHERE l.lead_src = '太陽光') / SUM(dm.demand) FILTER (WHERE l.lead_src = '太陽光') * 100, 2) AS DOUBLE) AS solar_ratio, CAST(round(SUM(rm.rev) FILTER (WHERE l.lead_src = '風力') / SUM(dm.demand) FILTER (WHERE l.lead_src = '風力') * 100, 2) AS DOUBLE) AS wind_ratio, CAST(round(SUM(rm.rev) FILTER (WHERE l.lead_src = '水力') / SUM(dm.demand) FILTER (WHERE l.lead_src = '水力') * 100, 2) AS DOUBLE) AS hydro_ratio, CAST(round(SUM(rm.rev) FILTER (WHERE l.lead_src = '太陽光') / 1000, 0) AS BIGINT) AS solar_sent_gwh, CAST(round(SUM(dm.demand) FILTER (WHERE l.lead_src = '太陽光') / 1000, 0) AS BIGINT) AS solar_demand_gwh, CAST(round(SUM(rm.rev) FILTER (WHERE l.lead_src = '風力') / 1000, 0) AS BIGINT) AS wind_sent_gwh, CAST(round(SUM(dm.demand) FILTER (WHERE l.lead_src = '風力') / 1000, 0) AS BIGINT) AS wind_demand_gwh, CAST(round(SUM(rm.rev) FILTER (WHERE l.lead_src = '水力') / 1000, 0) AS BIGINT) AS hydro_sent_gwh, CAST(round(SUM(dm.demand) FILTER (WHERE l.lead_src = '水力') / 1000, 0) AS BIGINT) AS hydro_demand_gwh FROM lead l JOIN dm USING (prefecture_code, city_and_county) JOIN rm ON rm.prefecture_code = l.prefecture_code AND rm.city_and_county = l.city_and_county AND rm.month = dm.month GROUP BY dm.month ORDER BY fy_month
```

```sql id=national
WITH d AS (SELECT prefecture_code, prefecture, city_and_county, SUM(total_demand_mwh) AS demand FROM enecho.electric_power.power_demand_by_municipality_monthly WHERE fiscal_year = 2025 GROUP BY 1, 2, 3), r AS (SELECT prefecture_code, city_and_county, SUM(total_mwh) AS rev, SUM(solar_mwh) AS solar, SUM(wind_mwh) AS wind, SUM(hydro_mwh) AS hydro, SUM(thermal_mwh) AS thermal, SUM(biomass_mwh) AS bio, SUM(geothermal_mwh) AS geo, SUM(nuclear_mwh) AS nuc, SUM(storage_battery_mwh) AS batt, SUM(other_mwh) AS oth FROM enecho.electric_power.reverse_power_flow_by_municipality_monthly WHERE fiscal_year = 2025 GROUP BY 1, 2), j AS (SELECT d.demand, r.rev, r.rev / d.demand * 100 AS ratio, CASE greatest(r.solar, r.wind, r.hydro, r.thermal, r.bio, r.geo, r.nuc, r.batt, r.oth) WHEN r.hydro THEN '水力' WHEN r.thermal THEN '火力' WHEN r.solar THEN '太陽光' WHEN r.wind THEN '風力' WHEN r.bio THEN 'バイオマス' WHEN r.nuc THEN '原子力' WHEN r.geo THEN '地熱' END AS lead_src FROM d JOIN r USING (prefecture_code, city_and_county) WHERE d.demand > 0) SELECT count(*) AS total_towns, count(*) FILTER (WHERE ratio > 100) AS over_towns, CAST(round(SUM(demand) / 1000000, 1) AS DOUBLE) AS demand_twh, CAST(round(SUM(rev) / 1000000, 1) AS DOUBLE) AS reverse_twh, CAST(round(SUM(rev) / SUM(demand) * 100, 1) AS DOUBLE) AS national_ratio, count(*) FILTER (WHERE ratio > 100 AND ratio <= 110) AS band_towns, count(*) FILTER (WHERE ratio > 100 AND ratio <= 110 AND lead_src = '火力') AS band_thermal_towns FROM j
```

```sql id=extremes
WITH d AS (SELECT prefecture_code, prefecture, city_and_county, SUM(total_demand_mwh) AS demand FROM enecho.electric_power.power_demand_by_municipality_monthly WHERE fiscal_year = 2025 GROUP BY 1, 2, 3), r AS (SELECT prefecture_code, city_and_county, SUM(total_mwh) AS rev, SUM(solar_mwh) AS solar, SUM(wind_mwh) AS wind, SUM(hydro_mwh) AS hydro, SUM(thermal_mwh) AS thermal, SUM(biomass_mwh) AS bio, SUM(geothermal_mwh) AS geo, SUM(nuclear_mwh) AS nuc, SUM(storage_battery_mwh) AS batt, SUM(other_mwh) AS oth FROM enecho.electric_power.reverse_power_flow_by_municipality_monthly WHERE fiscal_year = 2025 GROUP BY 1, 2) SELECT d.prefecture, d.city_and_county, CAST(round(r.rev / d.demand * 100) AS BIGINT) AS ratio, CASE greatest(r.solar, r.wind, r.hydro, r.thermal, r.bio, r.geo, r.nuc, r.batt, r.oth) WHEN r.hydro THEN '水力' WHEN r.thermal THEN '火力' WHEN r.solar THEN '太陽光' WHEN r.wind THEN '風力' WHEN r.bio THEN 'バイオマス' WHEN r.nuc THEN '原子力' WHEN r.geo THEN '地熱' END AS lead_src FROM d JOIN r USING (prefecture_code, city_and_county) WHERE d.demand > 0 ORDER BY r.rev / d.demand DESC, d.city_and_county LIMIT 10
```

```sql id=band
WITH d AS (SELECT prefecture_code, prefecture, city_and_county, SUM(total_demand_mwh) AS demand FROM enecho.electric_power.power_demand_by_municipality_monthly WHERE fiscal_year = 2025 GROUP BY 1, 2, 3), r AS (SELECT prefecture_code, city_and_county, SUM(total_mwh) AS rev, SUM(solar_mwh) AS solar, SUM(wind_mwh) AS wind, SUM(hydro_mwh) AS hydro, SUM(thermal_mwh) AS thermal, SUM(biomass_mwh) AS bio, SUM(geothermal_mwh) AS geo, SUM(nuclear_mwh) AS nuc, SUM(storage_battery_mwh) AS batt, SUM(other_mwh) AS oth FROM enecho.electric_power.reverse_power_flow_by_municipality_monthly WHERE fiscal_year = 2025 GROUP BY 1, 2), j AS (SELECT d.prefecture, d.city_and_county, r.rev / d.demand * 100 AS ratio, CASE greatest(r.solar, r.wind, r.hydro, r.thermal, r.bio, r.geo, r.nuc, r.batt, r.oth) WHEN r.hydro THEN '水力' WHEN r.thermal THEN '火力' WHEN r.solar THEN '太陽光' WHEN r.wind THEN '風力' WHEN r.bio THEN 'バイオマス' WHEN r.nuc THEN '原子力' WHEN r.geo THEN '地熱' END AS lead_src FROM d JOIN r USING (prefecture_code, city_and_county) WHERE d.demand > 0) SELECT prefecture, city_and_county, CAST(round(ratio, 1) AS DOUBLE) AS ratio FROM j WHERE ratio > 100 AND ratio <= 110 AND lead_src = '火力' ORDER BY ratio DESC, city_and_county
```

```sql id=coverage
SELECT min(year_month) AS first_month, max(year_month) AS last_month, count(DISTINCT year_month) AS months, min(fiscal_year) AS first_fy, max(fiscal_year) AS last_fy, CAST(count(*) / count(DISTINCT year_month) AS BIGINT) AS municipalities FROM enecho.electric_power.reverse_power_flow_by_municipality_monthly
```

```sql id=trend_by_source
WITH d AS (SELECT fiscal_year, prefecture_code, city_and_county, SUM(total_demand_mwh) AS demand FROM enecho.electric_power.power_demand_by_municipality_monthly GROUP BY 1, 2, 3), r AS (SELECT r.fiscal_year, r.prefecture_code, r.city_and_county, SUM(r.total_mwh) AS rev, SUM(r.solar_mwh) AS solar, SUM(r.wind_mwh) AS wind, SUM(r.hydro_mwh) AS hydro, SUM(r.thermal_mwh) AS thermal, SUM(r.biomass_mwh) AS bio, SUM(r.geothermal_mwh) AS geo, SUM(r.nuclear_mwh) AS nuc, SUM(r.storage_battery_mwh) AS batt, SUM(r.other_mwh) AS oth FROM enecho.electric_power.reverse_power_flow_by_municipality_monthly r GROUP BY 1, 2, 3), t AS (SELECT d.*, r.rev > d.demand AS is_over, CASE greatest(solar, wind, hydro, thermal, bio, geo, nuc, batt, oth) WHEN hydro THEN '水力' WHEN thermal THEN '火力' WHEN solar THEN '太陽光' WHEN wind THEN '風力' WHEN bio THEN 'バイオマス' WHEN nuc THEN '原子力' WHEN geo THEN '地熱' ELSE 'その他' END AS lead_src FROM d JOIN r USING (fiscal_year, prefecture_code, city_and_county) WHERE d.demand > 0) SELECT lead_src, count(*) FILTER (WHERE fiscal_year = 2022) AS fy2022, count(*) FILTER (WHERE fiscal_year = 2023) AS fy2023, count(*) FILTER (WHERE fiscal_year = 2024) AS fy2024, count(*) FILTER (WHERE fiscal_year = 2025) AS fy2025 FROM t WHERE is_over GROUP BY lead_src ORDER BY fy2025 DESC, lead_src
```

```sql id=turnover
WITH d AS (SELECT fiscal_year, prefecture_code, city_and_county, SUM(total_demand_mwh) AS demand FROM enecho.electric_power.power_demand_by_municipality_monthly GROUP BY 1, 2, 3), r AS (SELECT r.fiscal_year, r.prefecture_code, r.city_and_county, SUM(r.total_mwh) AS rev, SUM(r.solar_mwh) AS solar, SUM(r.wind_mwh) AS wind, SUM(r.hydro_mwh) AS hydro, SUM(r.thermal_mwh) AS thermal, SUM(r.biomass_mwh) AS bio, SUM(r.geothermal_mwh) AS geo, SUM(r.nuclear_mwh) AS nuc, SUM(r.storage_battery_mwh) AS batt, SUM(r.other_mwh) AS oth FROM enecho.electric_power.reverse_power_flow_by_municipality_monthly r GROUP BY 1, 2, 3), t AS (SELECT d.*, r.rev > d.demand AS is_over, CASE greatest(solar, wind, hydro, thermal, bio, geo, nuc, batt, oth) WHEN hydro THEN '水力' WHEN thermal THEN '火力' WHEN solar THEN '太陽光' WHEN wind THEN '風力' WHEN bio THEN 'バイオマス' WHEN nuc THEN '原子力' WHEN geo THEN '地熱' ELSE 'その他' END AS lead_src FROM d JOIN r USING (fiscal_year, prefecture_code, city_and_county) WHERE d.demand > 0) SELECT count(*) FILTER (WHERE b.is_over AND NOT a.is_over) AS entered, count(*) FILTER (WHERE a.is_over AND NOT b.is_over) AS left_towns, count(*) FILTER (WHERE a.is_over AND NOT b.is_over AND a.lead_src = '水力') AS left_hydro FROM t a JOIN t b USING (prefecture_code, city_and_county) WHERE a.fiscal_year = 2024 AND b.fiscal_year = 2025
```

```sql id=low_months
WITH d AS (SELECT fiscal_year, prefecture_code, city_and_county, SUM(total_demand_mwh) AS demand FROM enecho.electric_power.power_demand_by_municipality_monthly GROUP BY 1, 2, 3), r AS (SELECT r.fiscal_year, r.prefecture_code, r.city_and_county, SUM(r.total_mwh) AS rev, SUM(r.solar_mwh) AS solar, SUM(r.wind_mwh) AS wind, SUM(r.hydro_mwh) AS hydro, SUM(r.thermal_mwh) AS thermal, SUM(r.biomass_mwh) AS bio, SUM(r.geothermal_mwh) AS geo, SUM(r.nuclear_mwh) AS nuc, SUM(r.storage_battery_mwh) AS batt, SUM(r.other_mwh) AS oth FROM enecho.electric_power.reverse_power_flow_by_municipality_monthly r GROUP BY 1, 2, 3), t AS (SELECT d.*, r.rev > d.demand AS is_over, CASE greatest(solar, wind, hydro, thermal, bio, geo, nuc, batt, oth) WHEN hydro THEN '水力' WHEN thermal THEN '火力' WHEN solar THEN '太陽光' WHEN wind THEN '風力' WHEN bio THEN 'バイオマス' WHEN nuc THEN '原子力' WHEN geo THEN '地熱' ELSE 'その他' END AS lead_src FROM d JOIN r USING (fiscal_year, prefecture_code, city_and_county) WHERE d.demand > 0) , m AS (SELECT t.lead_src, prefecture_code, city_and_county, dm.month, SUM(dm.total_demand_mwh) AS demand, SUM(rm.total_mwh) AS rev FROM t JOIN enecho.electric_power.power_demand_by_municipality_monthly dm USING (fiscal_year, prefecture_code, city_and_county) JOIN enecho.electric_power.reverse_power_flow_by_municipality_monthly rm USING (fiscal_year, prefecture_code, city_and_county, month) WHERE t.fiscal_year = 2025 AND t.is_over GROUP BY ALL) SELECT lead_src, count(DISTINCT (prefecture_code, city_and_county)) AS towns, count(DISTINCT (prefecture_code, city_and_county)) FILTER (WHERE rev < demand) AS any_low, count(*) FILTER (WHERE month = 4 AND rev < demand) AS low_04, count(*) FILTER (WHERE month = 5 AND rev < demand) AS low_05, count(*) FILTER (WHERE month = 6 AND rev < demand) AS low_06, count(*) FILTER (WHERE month = 7 AND rev < demand) AS low_07, count(*) FILTER (WHERE month = 8 AND rev < demand) AS low_08, count(*) FILTER (WHERE month = 9 AND rev < demand) AS low_09, count(*) FILTER (WHERE month = 10 AND rev < demand) AS low_10, count(*) FILTER (WHERE month = 11 AND rev < demand) AS low_11, count(*) FILTER (WHERE month = 12 AND rev < demand) AS low_12, count(*) FILTER (WHERE month = 1 AND rev < demand) AS low_01, count(*) FILTER (WHERE month = 2 AND rev < demand) AS low_02, count(*) FILTER (WHERE month = 3 AND rev < demand) AS low_03 FROM m WHERE lead_src IN ('水力', '風力', '太陽光') GROUP BY lead_src ORDER BY towns DESC
```
