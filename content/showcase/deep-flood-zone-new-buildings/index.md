---
format: 2
title: 2010年代に岐阜市で建った建物の65%は、洪水で3m以上浸かると想定される場所にあります
description: 3D都市モデルPLATEAUの建物の建築年と洪水の浸水深を重ねました。岐阜市では2010年代に建った建物の65.3%が3m以上浸かる想定の場所にあり、1950〜2000年代に建った建物の50.5%を上回ります。
publishedAt: 2026-11-15
updatedAt: 2026-11-21
author:
  name: UD
  url: https://udus.dev
tags:
  - 防災
  - 洪水
  - 都市計画
  - PLATEAU
datasets:
  - queria/plateau
sources:
  - title: 3D都市モデル PLATEAU オープンデータ
    url: https://www.mlit.go.jp/plateau/open-data/
    publisher: 国土交通省
  - title: 洪水浸水想定区域図・洪水ハザードマップ
    url: https://www.mlit.go.jp/river/bousai/main/saigai/tisiki/syozaiti/index.html
    publisher: 国土交通省
agentHint: 埼玉県の市町だけに絞って、洪水で3m以上浸かると想定される場所に建つ建物の割合を建った年代ごとに出して。1950〜2000年代と2010年代でどの市町が上がったかも比べて
socialAnnounce: |-
  PLATEAUの建物の建築年と浸水深を重ねました。

  岐阜市で2010年代に建った建物の65.3%は3m以上浸かる想定の場所にあります。1950〜2000年代の建物では50.5%です。防災指針の検討に。
  Queriaは行政のオープンデータを業務で使える形に整えて公開しています。
---

岐阜市で2010年代に建った建物の65.3%は、洪水で3m以上浸かると想定される場所にあります。1950〜2000年代に建った建物では50.5%でした。建築年の分かる97市町村で建物の建築年と浸水深を1棟ずつ重ねると、3m以上浸かる場所に建つ割合は、2010年代に建った建物でも1950〜2000年代に建った建物より下がっていませんでした（11.1%と11.7%）。岐阜市と岡山市では上がっています。

立地適正化計画の防災指針では、浸水が深い場所にどれだけの建物と人がいるかを集計します。その建物が古い市街地に残る建物なのか、いまも新しく建っている建物なのかは、建築年と浸水深を重ねると判定できます。

## 岐阜市では、2010年代に建った建物の65.3%が3m以上浸かる場所にある

この記事では、国土交通省の[3D都市モデル PLATEAU](https://www.mlit.go.jp/plateau/open-data/)の建物データを使います。

| テーブル                     | 内容                                                                                                             |
| ---------------------------- | ---------------------------------------------------------------------------------------------------------------- |
| `plateau.buildings.buildings`      | 建物1棟が1行。用途・高さ・階数のほか、一部の市区町村では建築年（`year_of_construction`）を持つ                   |
| `plateau.buildings.building_risks` | 建物1棟と浸水・土砂災害の想定1つが1行。洪水は河川と想定の規模ごとに浸水深の区分（`rank`）と深さ（`depth_m`）を持つ |
| `plateau.buildings.source_files`        | 取り込んだ市区町村と、PLATEAU のデータの年度                                                                     |

浸水深は、[洪水浸水想定区域](https://www.mlit.go.jp/river/bousai/main/saigai/tisiki/syozaiti/index.html)のうち、想定し得る最大規模の降雨で川があふれた場合（`scale` が L2）の値です。1棟に複数の川の想定が付くときは、最も深いものを使います。

建築年が分かり、洪水の想定が付いていて、属性のもとになった都市計画基礎調査が2021年以降の97市町村について、1950年から2019年までに建った約323万棟を集計しました。建築年は今も残っている建物にしか無いので、古い年代の割合は、その年代に建って今も残る建物のうちの割合です。

次の図は、建った年代ごとに、3m以上浸かると想定される場所に建つ建物の割合を示しています。

2つの図には、初回公開時に保存した2026年11月15日時点の集計値を使っています。

```sql id=buildings
-- 建った年代・浸水深の区分ごとの棟数（市町村別）
-- 対象: 建築年が分かり、洪水（想定最大規模）の想定が付き、都市計画基礎調査が2021年以降の市町村
WITH risk AS (
  -- 建物ごとの最も深い浸水深（想定最大規模の洪水、全河川）
  SELECT gml_id, max(TRY_CAST(rank_code AS INTEGER)) >= 3 OR max(depth_m) >= 3 AS deep
  FROM plateau.buildings.building_risks
  WHERE hazard = '洪水' AND scale LIKE 'L2%'
  GROUP BY gml_id
),
flood_cities AS (
  SELECT DISTINCT city_code FROM plateau.buildings.building_risks
  WHERE hazard = '洪水' AND scale LIKE 'L2%'
)
SELECT
  s.prefecture || ' ' || s.city_and_county AS city,
  b.year_of_construction // 10 * 10 AS decade,
  CASE WHEN r.deep THEN '3m以上' WHEN r.gml_id IS NOT NULL THEN '3m未満' ELSE '想定なし' END AS depth_class,
  count(*) AS buildings
FROM plateau.buildings.buildings b
JOIN plateau.buildings.source_files s ON s.city_code = b.source_city_code
LEFT JOIN risk r USING (gml_id)
WHERE b.year_of_construction BETWEEN 1950 AND 2019
  AND b.survey_year >= 2021
  AND b.city_code IN (SELECT city_code FROM flood_cities)
GROUP BY ALL
ORDER BY city, decade, depth_class
```

```sql id=buildings_v
SELECT *, ("decade" || '年代') AS "label" FROM (SELECT *, (("deep" / "total") * 100) AS "pct" FROM (SELECT "series", "decade", sum("deep") AS "deep", sum("buildings") AS "total" FROM (SELECT *, CASE WHEN ("depth_class" = '3m以上') THEN "buildings" ELSE 0 END AS "deep" FROM (SELECT *, CASE WHEN ("city" = '岐阜県 岐阜市') THEN '岐阜市' ELSE CASE WHEN ("city" = '岡山県 岡山市') THEN '岡山市' ELSE 'ほかの95市町村' END END AS "series" FROM (SELECT * FROM "buildings"))) GROUP BY "series", "decade"))
```

```sql id=decade_snapshot
SELECT series, decade, deep, total, decade || '年代' AS label,
       (deep / total) * 100 AS pct
FROM (VALUES
  ('ほかの95市町村', 1950, 2511, 47175),
  ('岐阜市', 1950, 3634, 6899),
  ('岡山市', 1950, 1641, 7305),
  ('ほかの95市町村', 1960, 13127, 196712),
  ('岐阜市', 1960, 10912, 20755),
  ('岡山市', 1960, 6038, 19627),
  ('ほかの95市町村', 1970, 34948, 499735),
  ('岐阜市', 1970, 15457, 33979),
  ('岡山市', 1970, 16856, 56984),
  ('ほかの95市町村', 1980, 39273, 539204),
  ('岐阜市', 1980, 13484, 26867),
  ('岡山市', 1980, 13862, 52202),
  ('ほかの95市町村', 1990, 44337, 598931),
  ('岐阜市', 1990, 13167, 26333),
  ('岡山市', 1990, 15660, 55111),
  ('ほかの95市町村', 2000, 37039, 505961),
  ('岐阜市', 2000, 11528, 20278),
  ('岡山市', 2000, 12075, 39505),
  ('ほかの95市町村', 2010, 31066, 426988),
  ('岐阜市', 2010, 12305, 18830),
  ('岡山市', 2010, 12475, 31857)
) AS snapshot(series, decade, deep, total)
ORDER BY decade, series
```

```spec id=b2 title="洪水で3m以上浸かると想定される場所に建つ建物の割合（建った年代別）"
{
  "plot": [
    {
      "mark": "line",
      "data": {
        "from": "decade_snapshot"
      },
      "x": "label",
      "y": "pct",
      "stroke": "series",
      "tip": true,
      "channels": {
        "3m以上の場所の棟数": "deep",
        "棟数": "total"
      }
    },
    {
      "mark": "dot",
      "data": {
        "from": "decade_snapshot"
      },
      "x": "label",
      "y": "pct",
      "tip": true,
      "channels": {
        "3m以上の場所の棟数": "deep",
        "棟数": "total"
      },
      "fill": "series"
    },
    {
      "legend": "color"
    }
  ],
  "colorLabel": null,
  "xLabel": "建った年代",
  "yLabel": "3m以上浸かる想定の場所に建つ割合（%）",
  "yZero": true,
  "xScale": "point",
  "height": 320
}
```

岐阜市では、1950〜2000年代に建った建物の50.5%が3m以上浸かる想定の場所にあります。2010年代に建った建物では65.3%で、18,830棟のうち12,305棟です。2000年代の56.8%からも上がっています。岡山市も、1950〜2000年代の28.7%に対して2010年代は39.2%です。

ほかの95市町村をまとめると、割合は1970年代から2010年代まで7.0〜7.4%の間にあり、下がっていません。97市町村の合計では、1950〜2000年代に建った建物の11.1%に対して、2010年代は11.7%です。1950〜60年代は12.7%ですが、この年代に建って取り壊された建物は数に入らないので、当時建った建物全体の割合とは比較できません。1980〜2000年代の10.7〜10.8%から2010年代に上がった分は、岐阜市と岡山市によるものです。

## 32市町のうち21で、2010年代に建った建物のほうが深い場所にある

3m以上浸かる想定の場所に、建築年の分かる建物が1,000棟以上ある32市町について、1950〜2000年代に建った建物と2010年代に建った建物で、3m以上の場所に建つ割合を比較しました。灰色の点が1950〜2000年代、色の付いた点が2010年代で、色は2010年代のほうが高いか低いかを表します。

```sql id=buildings_v_2
SELECT *, CASE WHEN ("new" >= "old") THEN '2010年代のほうが高い' ELSE '2010年代のほうが低い' END AS "dir" FROM (SELECT * FROM (PIVOT (SELECT *, (("deep" / "total") * 100) AS "pct" FROM (SELECT * FROM (SELECT *, sum("deep") OVER (PARTITION BY "city") AS "deep_all" FROM (SELECT "city", "period", sum("deep") AS "deep", sum("buildings") AS "total" FROM (SELECT *, CASE WHEN ("depth_class" = '3m以上') THEN "buildings" ELSE 0 END AS "deep" FROM (SELECT *, CASE WHEN ("decade" >= 2010) THEN 'new' ELSE 'old' END AS "period" FROM (SELECT * FROM "buildings"))) GROUP BY "city", "period")) WHERE ("deep_all" >= 1000))) ON "period" USING first("pct") GROUP BY "city"))
```

```sql id=buildings_v_2_v
SELECT * FROM "buildings_v_2" ORDER BY "new" DESC
```

```sql id=city_snapshot
WITH shares AS (
  SELECT city, (coalesce(old_deep, 0) / old_total) * 100 AS old,
         (coalesce(new_deep, 0) / new_total) * 100 AS new
  FROM (VALUES
  ('京都府 京都市', 20697, 295861, 3232, 42190),
  ('佐賀県 鳥栖市', 1350, 18070, 244, 2950),
  ('埼玉県 ふじみ野市', 2030, 24086, 510, 5765),
  ('埼玉県 三郷市', 4606, 15108, 1497, 5758),
  ('埼玉県 久喜市', 14579, 41377, 3304, 8018),
  ('埼玉県 加須市', 3869, 16194, 957, 4168),
  ('埼玉県 吉見町', 2715, 6070, 417, 651),
  ('埼玉県 富士見市', 5617, 20150, 1036, 5376),
  ('埼玉県 川島町', 7499, 8956, 909, 1049),
  ('埼玉県 幸手市', 4507, 6325, 643, 918),
  ('埼玉県 志木市', 7840, 12451, 1874, 3200),
  ('埼玉県 戸田市', 10915, 16241, 857, 1471),
  ('埼玉県 春日部市', 14001, 41599, 2781, 8812),
  ('埼玉県 朝霞市', 1854, 19284, 212, 3395),
  ('埼玉県 羽生市', 2461, 18593, 488, 3047),
  ('埼玉県 蕨市', 2200, 11772, 471, 2706),
  ('埼玉県 鴻巣市', 5634, 28024, 1578, 6294),
  ('大阪府 守口市', 2475, 4888, 590, 906),
  ('山口県 周南市', 939, 30348, 203, 2877),
  ('岐阜県 岐阜市', 68182, 135111, 12305, 18830),
  ('岡山県 岡山市', 66132, 230734, 12475, 31857),
  ('広島県 三次市', 5038, 10788, 753, 1422),
  ('広島県 広島市', 18840, 50784, 2990, 9017),
  ('広島県 竹原市', 2589, 9217, 296, 668),
  ('愛知県 豊橋市', 4361, 99158, 724, 17736),
  ('福島県 福島市', 1193, 68364, 284, 11904),
  ('長野県 茅野市', 1938, 8448, 292, 1160),
  ('静岡県 三島市', 1249, 33466, 227, 5405),
  ('静岡県 磐田市', 1293, 66887, 257, 10132),
  ('静岡県 袋井市', 1781, 33228, 370, 5562),
  ('静岡県 静岡市', 2722, 182557, 341, 20843),
  ('高知県 いの町', 2930, 4460, 367, 442)
  ) AS snapshot(city, old_deep, old_total, new_deep, new_total)
)
SELECT city, old, new,
       CASE WHEN new >= old THEN '2010年代のほうが高い'
            ELSE '2010年代のほうが低い' END AS dir
FROM shares
ORDER BY new DESC, city
```

```spec id=b4 title="3m以上浸かる想定の場所に建つ建物の割合。1950〜2000年代に建った建物と2010年代に建った建物（3m以上の場所に建築年の分かる建物が1,000棟以上ある32市町）"
{
  "plot": [
    {
      "mark": "ruleY",
      "data": {
        "from": "city_snapshot"
      },
      "y": "city",
      "x1": "old",
      "x2": "new",
      "sort": {
        "y": "data"
      },
      "stroke": "dir",
      "strokeWidth": 3
    },
    {
      "mark": "dot",
      "data": {
        "from": "city_snapshot"
      },
      "x": "old",
      "y": "city",
      "sort": {
        "y": "data"
      },
      "fill": "#94a3b8",
      "r": 4.4,
      "tip": true,
      "channels": {
        "2010年代（%）": "new"
      }
    },
    {
      "mark": "dot",
      "data": {
        "from": "city_snapshot"
      },
      "x": "new",
      "y": "city",
      "sort": {
        "y": "data"
      },
      "fill": "dir",
      "r": 5,
      "tip": true,
      "channels": {
        "1950〜2000年代（%）": "old"
      }
    },
    {
      "legend": "color"
    }
  ],
  "colorDomain": [
    "2010年代のほうが高い",
    "2010年代のほうが低い"
  ],
  "colorRange": [
    "#2166ac",
    "#b2182b"
  ],
  "colorLabel": null,
  "xLabel": "3m以上浸かる想定の場所に建つ割合（%）",
  "xZero": true,
  "yLabel": null,
  "yScale": "point",
  "height": 640
}
```

32市町のうち21で、2010年代に建った建物のほうが3m以上の場所に建つ割合が高くなっています。岐阜市・岡山市のほか、大阪府守口市は50.6%から65.1%、広島県竹原市は28.1%から44.3%、埼玉県吉見町は44.7%から64.1%、高知県いの町は65.7%から83.0%です。下がったのは11市町で、埼玉県戸田市は67.2%から58.3%、富士見市は27.9%から19.3%になりました。

## 自分の市町村で集計するには

- 防災指針で居住誘導区域から浸水の深い区域を外すかを検討するとき、その区域にある建物を建った年代で分けると、古い市街地の建物が中心なのか、新しい住宅地が広がっているのかが分かります。新しい住宅地が広がっている区域は、建て替えの時期を待って移転を促すことが難しいので、避難の計画を先に詰める対象になります
- 岐阜市・岡山市のように2010年代の建物の割合が上がっている市では、`building` の代表点（`lng`・`lat`）で2010年代に建った建物を地図に置き、浸水深の区分で色を分けると、深い場所で建物が増えた地区を特定できます
- 2010年代に深い場所に建った建物を `building` の用途と階数で分けると、深く浸かったときに上の階へ逃げられない平屋の住宅のように、避難計画で対策が必要な新しい建物を集計できます

## データの出典

本記事は国土交通省の [3D都市モデル PLATEAU](https://www.mlit.go.jp/plateau/open-data/) の建物データ（建築年は各市町村の都市計画基礎調査、浸水深は[洪水浸水想定区域](https://www.mlit.go.jp/river/bousai/main/saigai/tisiki/syozaiti/index.html)の想定最大規模）を、2026-11-15 時点で集計しています。

Queriaは、PLATEAU の建物を1棟1行のテーブルにし、浸水・土砂災害の想定を建物ごとに結合して公開しています。本記事で使った[建物のテーブル](/datasets/queria/plateau/buildings/buildings)と[建物ごとの浸水深のテーブル](/datasets/queria/plateau/buildings/building_risks)から、自分の市町村の建物を年代や用途で分けて集計できます。


