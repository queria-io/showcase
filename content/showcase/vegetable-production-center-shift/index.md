---
format: 2
title: はくさいとキャベツの産地の重心は18年で27km南へ動き、移動の7割以上は収穫量のうち北海道・東北の割合が下がったためだった
description: 野菜38品目の産地の重心を2004年と2022年で比較しました。20km以上動いた17品目のうち南へは12品目で、うち7品目は北海道・東北の割合の変化が移動の半分以上を占めます。
ogDescription: 野菜の産地の重心が20km以上南へ動いた12品目のうち7品目は、北海道・東北の割合の変化が移動の半分以上を占めました。
publishedAt: 2026-12-21
author:
  name: UD
  url: https://udus.dev
tags:
  - 野菜
  - 農業
  - 作物統計
datasets:
  - queria/e_stat as e_stat
  - queria/nlftp as nlftp
sources:
  - title: 作物統計調査 作況調査（野菜）
    url: https://www.maff.go.jp/j/tokei/kouhyou/sakumotu/sakkyou_yasai/index.html
    publisher: 農林水産省
  - title: 国土数値情報 行政区域データ
    url: https://nlftp.mlit.go.jp/ksj/gml/datalist/KsjTmplt-N03-2025.html
    publisher: 国土交通省
agentHint: ほうれんそうとねぎについて、2004年・2010年・2016年・2022年の都道府県別の収穫量と都道府県の合計に占める割合を出して、割合が最も増えた県と最も減った県を比べて
socialAnnounce: |-
  はくさい・キャベツの産地の重心は18年で27km南へ動き、移動の7割以上は収穫量のうち北海道・東北の割合が下がったためでした。

  産地振興の計画に。Queriaは行政のオープンデータを業務で使える形に整えて公開しています
---

野菜38品目について、都道府県別の収穫量で重み付けした産地の重心を2004年と2022年で比較すると、20km以上動いた17品目のうち、北へ動いたのは5品目で、南へ動いたのは12品目でした。はくさいとキャベツはどちらも27.0km南へ動き、その移動の7割以上は、収穫量のうち北海道・東北の割合が下がったことで説明できます。南へ動いた12品目のうち7品目で、北海道・東北の割合の低下が移動の半分以上を占めます。「温暖化で野菜の産地は北へ移る」という見方が当てはまる品目は一部で、多くの品目では北の産地の割合が縮み、重心が南へ動いています。北へ最も大きく動いたたまねぎ（133.3km）は北海道の割合が上がった品目で、その移動の大半は2013年から2016年の間に起きています。

使ったのは農林水産省の[作物統計調査（作況調査・野菜）](https://www.maff.go.jp/j/tokei/kouhyou/sakumotu/sakkyou_yasai/index.html)です。Queriaでは `e_stat` の `crop.vegetable_production_by_prefecture_annual` として、品目・作型・都道府県ごとの作付面積・収穫量・出荷量を2003年産から公開しています。この調査は主産県だけを調べる年が多く、県の収穫量の合計がすべての品目で全国の収穫量の99%以上になるのは、2003〜2024年のうち2004年・2007年・2010年・2013年・2016年・2022年の6年です。分析の対象は、この6年の作型を合わせた年間の収穫量です。6年とも全国の値がある38品目では、県の収穫量の合計は全国の収穫量の99.0%以上、100.4%以下です。

```sql id=survey_years
-- 年ごとに、県の収穫量の合計が全国の99%以上になる品目の数（プロットはしない）
WITH t AS (
  SELECT crop, year,
    SUM(harvest_t) FILTER (WHERE area_code <> '00000') AS pref_t,
    MAX(harvest_t) FILTER (WHERE area_code = '00000') AS national_t
  FROM e_stat.crop.vegetable_production_by_prefecture_annual
  WHERE season = '計' AND subset IS NULL
  GROUP BY crop, year
)
SELECT year, COUNT(*) AS crops, COUNT(*) FILTER (WHERE pref_t >= national_t * 0.99) AS crops_99pct
FROM t
GROUP BY year
ORDER BY year
```

産地の重心は、各都道府県の緯度を収穫量で重み付けして平均した値です。都道府県の位置には、[国土数値情報の行政区域データ](https://nlftp.mlit.go.jp/ksj/gml/datalist/KsjTmplt-N03-2025.html)から、面積が最も大きい島（東京都なら本州側、鹿児島県なら九州側）の中心を使っています。緯度1度を111kmとして、南北の移動を距離に直しました。県の中での産地の移動は数値に表れず、北海道のように広い県ほどその影響が大きくなります。

```sql id=pref_lat
-- 都道府県ごとの、面積が最も大きい島の中心の緯度
SELECT prefecture_code, prefecture, ST_Y(ST_Centroid(ARG_MAX(g, ST_Area(g)))) AS lat
FROM (
  SELECT prefecture_code, prefecture, UNNEST(ST_Dump(geometry)).geom AS g
  FROM nlftp.boundary.prefectures
)
GROUP BY prefecture_code, prefecture
```

```sql id=veg
-- 県の合計が全国の99%以上になる6年の、品目・県ごとの年間の収穫量
SELECT v.crop, v.year, v.area_name, v.prefecture_code, v.harvest_t, p.lat
FROM e_stat.crop.vegetable_production_by_prefecture_annual v
JOIN pref_lat p ON p.prefecture_code = v.prefecture_code
WHERE v.season = '計'
  AND v.subset IS NULL
  AND v.area_code <> '00000'
  AND v.harvest_t IS NOT NULL
  AND v.year IN (2004, 2007, 2010, 2013, 2016, 2022)
  AND v.crop IN (
    SELECT crop FROM e_stat.crop.vegetable_production_by_prefecture_annual
    WHERE season = '計' AND subset IS NULL AND area_code = '00000'
      AND year IN (2004, 2007, 2010, 2013, 2016, 2022)
    GROUP BY crop HAVING COUNT(DISTINCT year) = 6
  )
```

```sql id=coverage
-- 6年それぞれで、県の収穫量の合計が全国の収穫量の何%か（プロットはしない）
WITH nat AS (
  SELECT crop, year, harvest_t AS national_t
  FROM e_stat.crop.vegetable_production_by_prefecture_annual
  WHERE season = '計' AND subset IS NULL AND area_code = '00000'
)
SELECT COUNT(DISTINCT v.crop) AS crops, COUNT(*) AS crop_years,
  FLOOR(MIN(v.pref_t / n.national_t) * 1000) / 10 AS min_pct_floor,
  CEIL(MAX(v.pref_t / n.national_t) * 1000) / 10 AS max_pct_ceil
FROM (SELECT crop, year, SUM(harvest_t) AS pref_t FROM veg GROUP BY crop, year) v
JOIN nat n USING (crop, year)
```

```sql id=center
-- 品目・年ごとの、収穫量で重み付けした産地の重心の緯度
SELECT crop, year, SUM(harvest_t * lat) / SUM(harvest_t) AS lat, SUM(harvest_t) AS harvest_t
FROM veg
GROUP BY crop, year
```

## 20km以上動いた17品目のうち、北へは5品目、南へは12品目

2004年から2022年に、産地の重心が南北にどれだけ動いたかを品目ごとに集計しました。プラスが北、マイナスが南です。

```sql id=shift
-- 2004年から2022年に産地の重心が南北に動いた距離（緯度1度=111km）
SELECT
  crop,
  ROUND((MAX(lat) FILTER (WHERE year = 2022) - MAX(lat) FILTER (WHERE year = 2004)) * 111, 1) AS km,
  CASE WHEN MAX(lat) FILTER (WHERE year = 2022) > MAX(lat) FILTER (WHERE year = 2004) THEN '北へ' ELSE '南へ' END AS direction
FROM center
GROUP BY crop
ORDER BY km DESC
```

```sql id=shift_count
-- 北へ動いた品目と南へ動いた品目の数（プロットはしない）
SELECT direction, COUNT(*) AS crops, COUNT(*) FILTER (WHERE ABS(km) >= 20) AS over_20km
FROM shift
GROUP BY direction
```

```spec title="野菜38品目の産地の重心の南北の移動（2004年→2022年）"
plot:
  - mark: barX
    data: { from: shift }
    x: km
    y: crop
    sort: { y: "-x" }
    fill: direction
    tip: true
  - mark: ruleX
    x: 0
  - legend: color
colorDomain: ["北へ", "南へ"]
colorRange: ["#2166ac", "#b2182b"]
colorLabel: null
xLabel: 産地の重心の南北の移動（km、プラスが北）
xGrid: true
yLabel: null
marginLeft: 100
height: 760
```

北へ20km以上動いたのは、たまねぎ（133.3km）、やまのいも（84.8km）、えだまめ（68.7km）、ごぼう（40.9km）、かぼちゃ（39.8km）の5品目です。南へ20km以上動いたのは12品目で、スイートコーン（52.4km）、アスパラガス（50.6km）、さやえんどう（45.6km）が大きく、はくさい・キャベツ（27.0km）、ほうれんそう（26.5km）、きゅうり（25.7km）、にら（24.7km）のように、毎日売り場に並ぶ葉物や果菜も含まれます。

移動が20km未満の21品目は、北へ動いた品目が9、南へ動いた品目が12です。38品目すべてで数えても北へ14品目、南へ24品目で、南へ動いた品目のほうが多くなります。ここでの件数はいずれも2004年と2022年の2時点の比較で、途中の年の推移は後の節で示します。

## 北へ大きく動いた品目は、北海道か青森県の割合が上がった

重心が20km以上動いた17品目について、2004年から2022年に収穫量の割合が最も増えた県と、最も減った県を並べました。割合の分母は都道府県の収穫量の合計で、全国の収穫量の99.0%以上にあたります。値の無い県は0%としています。

```sql id=share
-- 品目・県ごとの、都道府県の収穫量の合計に占める割合（2004年と2022年）
WITH s AS (
  SELECT crop, year, area_name, prefecture_code,
    100.0 * harvest_t / SUM(harvest_t) OVER (PARTITION BY crop, year) AS pct
  FROM veg
  WHERE year IN (2004, 2022)
)
SELECT crop, area_name, prefecture_code,
  ROUND(COALESCE(MAX(pct) FILTER (WHERE year = 2004), 0), 1) AS pct_2004,
  ROUND(COALESCE(MAX(pct) FILTER (WHERE year = 2022), 0), 1) AS pct_2022,
  ROUND(ROUND(COALESCE(MAX(pct) FILTER (WHERE year = 2022), 0), 1) - ROUND(COALESCE(MAX(pct) FILTER (WHERE year = 2004), 0), 1), 1) AS diff,
  COALESCE(MAX(pct) FILTER (WHERE year = 2022), 0) - COALESCE(MAX(pct) FILTER (WHERE year = 2004), 0) AS diff_raw
FROM s
GROUP BY crop, area_name, prefecture_code
```

```sql id=movers
-- 重心が20km以上動いた品目ごとに、割合が最も増えた県と最も減った県
WITH m AS (
  SELECT crop,
    ARG_MAX(area_name || '（' || pct_2004 || '%→' || pct_2022 || '%）', diff_raw) AS gain,
    ARG_MIN(area_name || '（' || pct_2004 || '%→' || pct_2022 || '%）', diff_raw) AS loss
  FROM share
  GROUP BY crop
)
SELECT s.crop AS '品目', s.direction AS '向き', s.km AS '移動(km)', m.gain AS '割合が最も増えた県', m.loss AS '割合が最も減った県'
FROM shift s
JOIN m USING (crop)
WHERE ABS(s.km) >= 20
ORDER BY s.km DESC
```

```spec
input: table
from: movers
```

北へ20km以上動いた5品目では、割合が最も増えた県はすべて北海道か青森県です。たまねぎは北海道の割合が54.4%から67.8%に上がり、佐賀県は11.4%から6.9%に下がりました。やまのいもは北海道が34.0%から49.3%に上がり、2004年に1位だった青森県（36.5%）を2022年には上回っています。えだまめは北海道が3.7%から13.5%に上がりました。やまのいもの84.8kmのうち、2016年から2022年の間の移動が71.9kmを占めます。北海道の中心は北緯43.4度で、関東の茨城県（36.3度）や千葉県（35.5度）より7〜8度北にあります。北海道の割合が上がると、重心はそのぶん大きく北へ動きます。

```sql id=lat_ref
-- 本文で挙げる県の中心の緯度（プロットはしない）
SELECT prefecture, ROUND(lat, 1) AS lat
FROM pref_lat
WHERE prefecture IN ('北海道', '青森県', '茨城県', '千葉県', '長野県', '愛知県', '佐賀県')
ORDER BY lat DESC
```

## 南へ動いた12品目のうち7品目は、北海道・東北の割合の変化が移動の半分以上を占める

重心の移動は、県ごとの「割合の変化 ×（その県の緯度 − 2004年の重心の緯度）」を合計した値に一致します。北の県の割合が下がっても、南の県の割合が上がっても、重心は南へ動きます。そこで20km以上動いた17品目の移動を、北海道と東北6県（青森・岩手・宮城・秋田・山形・福島）の割合の変化による分と、それ以外の40都府県による分に分けました。

```sql id=split
-- 重心の移動を、北海道・東北7道県の分と、それ以外の40都府県の分に分ける（km）
WITH c AS (
  SELECT s.crop,
    CASE WHEN s.prefecture_code <= '07' THEN '北海道・東北' ELSE 'それ以外の都府県' END AS region,
    SUM(s.diff_raw / 100 * (p.lat - ce.lat) * 111) AS km
  FROM share s
  JOIN pref_lat p ON p.prefecture_code = s.prefecture_code
  JOIN center ce ON ce.crop = s.crop AND ce.year = 2004
  GROUP BY s.crop, region
)
SELECT c.crop, c.region, ROUND(c.km, 1) AS km, sh.km AS total_km,
  ROUND(c.km / sh.km * 100) AS share_pct
FROM c
JOIN shift sh ON sh.crop = c.crop
WHERE ABS(sh.km) >= 20
ORDER BY sh.km, c.region
```

```sql id=split_count
-- 南へ20km以上動いた品目のうち、北海道・東北の分が移動の半分以上を占める品目（プロットはしない）
SELECT COUNT(*) AS crops, COUNT(*) FILTER (WHERE share_pct >= 50) AS over_half,
  STRING_AGG(crop, '・' ORDER BY total_km) FILTER (WHERE share_pct >= 50) AS crops_over_half
FROM split
WHERE region = '北海道・東北' AND total_km < 0
```

```spec title="産地の重心の移動の内訳（2004年→2022年、km、プラスが北）"
plot:
  - mark: barX
    data: { from: split }
    x: km
    y: crop
    fill: region
    sort: { y: "x" }
    tip: true
    channels:
      移動の合計: total_km
      合計に占める割合（%）: share_pct
  - mark: ruleX
    x: 0
  - legend: color
colorDomain: ["北海道・東北", "それ以外の都府県"]
colorRange: ["#3182bd", "#cbd5e1"]
colorLabel: null
xLabel: 重心の移動への寄与（km、プラスが北）
xGrid: true
yLabel: null
marginLeft: 100
height: 480
```

```sql id=region_share
-- 北海道・東北7道県の割合の合計（2004年と2022年、%）
SELECT v.crop,
  ROUND(100.0 * SUM(v.harvest_t) FILTER (WHERE v.year = 2004 AND v.prefecture_code <= '07') / SUM(v.harvest_t) FILTER (WHERE v.year = 2004), 1) AS pct_2004,
  ROUND(100.0 * SUM(v.harvest_t) FILTER (WHERE v.year = 2022 AND v.prefecture_code <= '07') / SUM(v.harvest_t) FILTER (WHERE v.year = 2022), 1) AS pct_2022
FROM veg v
JOIN shift s ON s.crop = v.crop
WHERE ABS(s.km) >= 20
GROUP BY v.crop
ORDER BY v.crop
```

南へ20km以上動いた12品目のうち、北海道・東北の分が移動の半分以上を占めるのは、スイートコーン・アスパラガス・セルリー・カリフラワー・はくさい・キャベツ・ほうれんそうの7品目です。はくさいは29.4km、ほうれんそうは27.2kmが北海道・東北の分で、それ以外の都府県の分はそれぞれ北へ2.5km、0.7kmでした。キャベツは27.0kmのうち19.1kmです。スイートコーン（52%）とアスパラガス（54%）は、北海道・東北の分が半分に近い品目です。7品目はいずれも北海道・東北の割合の合計が下がっていて、はくさいは13.9%から8.2%、キャベツは11.7%から8.5%に下がりました。

残りの5品目は、北海道・東北以外の県の変化が主な理由です。さやえんどうは鹿児島県の割合が14.3%から25.8%に上がり、和歌山県が14.6%から3.7%に下がって、移動のうち38.6kmがそれ以外の都府県の分です。にらは高知県が18.8%から26.4%に上がり、にんにくは北海道・東北の分が北へ6.7kmある一方で、それ以外の都府県の分が南へ43.3kmありました。

## はくさいの重心は、6時点のどこでも前の時点より南にある

2004年の位置からの南北の移動を、県の合計が全国の99%以上になる6年で並べました。北へ大きく動いた3品目と、南へ動いた3品目です。

```sql id=trend
-- 2004年の位置からの南北の移動距離（6年分）
SELECT crop, year, ROUND((lat - FIRST_VALUE(lat) OVER (PARTITION BY crop ORDER BY year)) * 111, 1) AS km
FROM center
WHERE crop IN ('たまねぎ', 'やまのいも', 'えだまめ', 'はくさい', 'キャベツ', 'トマト')
ORDER BY crop, year
```

```spec title="2004年の位置からの産地の重心の南北の移動"
plot:
  - mark: ruleY
    y: 0
  - mark: line
    data: { from: trend }
    x: year
    y: km
    stroke: crop
    tip: true
  - mark: dot
    data: { from: trend }
    x: year
    y: km
    fill: crop
    tip: true
  - legend: color
colorLabel: null
xLabel: 年産
xTickFormat: d
yLabel: 2004年の位置からの移動（km、プラスが北）
yGrid: true
height: 380
```

はくさいは2007年に10.3km、2010年に18.8km、2013年に21.7km、2016年に23.9km、2022年に27.0kmと、6時点を通じて南への移動が続いています。キャベツは2016年に36.2km南まで動き、2022年は27.0kmでした。トマトは2010年に15.0km南へ動いたあと、2022年まで15〜18km南の位置にあります。

たまねぎは2013年まで2004年の位置の北13.1kmから南9.5kmの範囲にあり、2016年に136.0km北へ動いて、2022年も133.3kmでした。やまのいもは2016年に12.9kmまで戻ったあと、2022年に84.8kmになっています。収穫量は年ごとに大きく動くので、2004年と2022年の2時点の差だけで判断せず、途中の4時点の推移もあわせて見る必要があります。

## はくさいの重心を南へ動かしたのは、北海道の割合の低下だった

はくさいの収穫量の割合（都道府県の合計に占める割合）が、2004年から2022年にどれだけ変わったかを都道府県ごとに塗り分けました。青は割合が増えた県、赤は減った県です。

```sql id=hakusai
-- はくさいの県別の割合の変化（2004年→2022年、ポイント）と、重心の移動への寄与（km）
-- 重心の移動 = 県ごとの（割合の変化 ×（県の緯度 − 2004年の重心の緯度））の合計
SELECT s.prefecture_code, s.area_name, s.pct_2004, s.pct_2022, s.diff,
  ROUND(s.diff_raw / 100 * (p.lat - c.lat) * 111, 1) AS contribution_km,
  ROUND(c.lat, 1) AS center_2004_lat
FROM share s
JOIN pref_lat p ON p.prefecture_code = s.prefecture_code
JOIN center c ON c.crop = s.crop AND c.year = 2004
WHERE s.crop = 'はくさい'
ORDER BY contribution_km
```

```sql id=hakusai_total
-- 県ごとの寄与の合計と、北海道の寄与（プロットはしない）
SELECT
  ROUND(SUM(s.diff_raw / 100 * (p.lat - c.lat) * 111), 1) AS total_km,
  ROUND(SUM(s.diff_raw / 100 * (p.lat - c.lat) * 111) FILTER (WHERE s.area_name = '北海道'), 1) AS hokkaido_km,
  ROUND(MAX(v.pct) FILTER (WHERE s.area_name = '茨城県') + MAX(v.pct) FILTER (WHERE s.area_name = '長野県'), 1) AS ibaraki_nagano_2022_pct
FROM share s
JOIN (
  SELECT prefecture_code, 100.0 * harvest_t / SUM(harvest_t) OVER () AS pct
  FROM veg WHERE crop = 'はくさい' AND year = 2022
) v ON v.prefecture_code = s.prefecture_code
JOIN pref_lat p ON p.prefecture_code = s.prefecture_code
JOIN center c ON c.crop = s.crop AND c.year = 2004
WHERE s.crop = 'はくさい'
```

```spec title="はくさいの収穫量に占める割合の変化（2004年→2022年、ポイント）"
map:
  - mark: area
    data: { from: hakusai }
    area: prefecture
    code: prefecture_code
    fill: diff
    label: area_name
    name: 割合の変化（ポイント）
    ends: ["減少", "増加"]
    popup: [area_name, pct_2004, pct_2022, diff, contribution_km]
longitude: 137.5
latitude: 38.3
zoom: 4.0
```

はくさいは茨城県の割合が20.0%から27.9%に、長野県が23.6%から26.7%に上がり、2県で都道府県の合計の54.6%を占めるようになりました。割合が下がったのは北海道（5.2%→2.7%）、愛知県（4.4%→2.2%）、福島県（2.8%→1.8%）などです。

はくさいの南への27.0kmのうち、20.4kmは北海道の割合の低下によるものです。宮崎県（3.4km）と大分県（2.6km）の割合の上昇も、重心を南へ動かしました。茨城県と長野県は2004年の重心（北緯36.2度）とほぼ同じ緯度にあるため、割合が大きく上がっても、重心への寄与は茨城県が北へ1.2km、長野県が南へ0.1kmです。南にある愛知県の割合の低下は、重心を北へ2.7km動かしています。地図の県をクリックすると、県ごとの寄与（`contribution_km`）を確認できます。

## 自県の割合が増えた品目と減った品目を、品目ごとに確認できる

「温暖化で産地が北へ移る」という見方は、20km以上動いた17品目のうち北へ動いた5品目にしか当てはまりませんでした。はくさい・キャベツ・ほうれんそうなどでは、北海道・東北の割合が下がって重心が南へ動いています。県の農政部で野菜の産地振興計画をつくる担当者は、同じ集計で次のことを確認できます。

- 自県の割合が18年で増えた品目と減った品目を一覧にし、計画で伸ばす品目と維持する品目を選ぶ材料にする
- 「温暖化で産地が北へ移る」という見通しで計画を立てる前に、対象の品目の重心が実際にどちらへ動いてきたかを6時点で確認する

次のSQLは、岩手県の品目ごとの、都道府県の合計に占める割合を2004年と2022年で比較します。`'岩手県'` を自県の名前に書き換えると、ほかの県でも使えます。

```sql
WITH v AS (
  SELECT crop, year, area_name,
    100.0 * harvest_t / SUM(harvest_t) OVER (PARTITION BY crop, year) AS pct
  FROM e_stat.crop.vegetable_production_by_prefecture_annual
  WHERE season = '計' AND subset IS NULL AND area_code <> '00000'
    AND harvest_t IS NOT NULL AND year IN (2004, 2022)
)
SELECT crop,
  ROUND(MAX(pct) FILTER (WHERE year = 2004), 1) AS pct_2004,
  ROUND(MAX(pct) FILTER (WHERE year = 2022), 1) AS pct_2022
FROM v
WHERE area_name = '岩手県'
GROUP BY crop
HAVING COUNT(*) = 2
ORDER BY pct_2022 - pct_2004 DESC
```

## データの出典

本記事は農林水産省の[作物統計調査（作況調査・野菜）](https://www.maff.go.jp/j/tokei/kouhyou/sakumotu/sakkyou_yasai/index.html)の都道府県別の収穫量と、国土交通省の[国土数値情報の行政区域データ](https://nlftp.mlit.go.jp/ksj/gml/datalist/KsjTmplt-N03-2025.html)を、2026年12月21日時点で集計しています。収穫量は年産ごとの値で、県の合計が全国の99%以上になる2004年・2007年・2010年・2013年・2016年・2022年を使っています。

野菜の産地がどの県へ移ってきたかは、年ごとの統計表を1品目ずつ見ているだけでは分かりません。Queriaは作物統計の野菜の表を、年産・品目・作型・都道府県の列を揃えた1つのテーブルとして公開し、主産県だけを調べた年は値が空になることをメタデータに添えています。本記事で使った[野菜の都道府県別の生産量のテーブル](/datasets/queria/e_stat/crop/vegetable_production_by_prefecture_annual)から、自県の担当品目の割合が18年でどう変わったかを確認し、他県の伸びている産地と比較できます。
