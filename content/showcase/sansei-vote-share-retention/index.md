---
format: 2
title: 参政党の比例得票率は、2025年と2026年のどちらも全1,876市区町村で2024年を上回りました
description: 参政党の比例代表の得票率を3回の国政選挙で市区町村別に比較します。2025年に2024年から増えた分のうち、2026年にも増えたままだった分は、中央値で49%でした。
publishedAt: 2026-12-19
author:
  name: UD
  url: https://udus.dev
tags:
  - 選挙
  - 比例代表
  - 市区町村
  - 人口
datasets:
  - queria/soumu as soumu
  - queria/e_stat as e_stat
sources:
  - title: 選挙関連資料（開票結果）
    url: https://www.soumu.go.jp/senkyo/senkyo_s/data/
    publisher: 総務省
  - title: 令和7年国勢調査 人口等基本集計
    url: https://www.stat.go.jp/data/kokusei/2025/index.html
    publisher: 総務省統計局
agentHint: 自分の県の市区町村ごとに、2024年衆院選・2025年参院選・2026年衆院選の比例代表で参政党以外の政党の得票率を並べて、2025年から2026年に最も下がった順に出して
socialAnnounce: |-
  参政党の比例代表の得票率は、1,876市区町村の合計で2024年衆院選3.4%、2025年参院選12.5%、2026年衆院選7.4%でした。2025年と2026年は、どの市区町村も2024年を上回っています。

  選挙報道や地域の動向把握に。
  Queriaは行政のオープンデータを業務で使える形に整えて公開しています
---

参政党の比例代表の得票率は、1,876市区町村の合計で、2024年10月の衆議院選挙が3.4%、2025年7月の参議院選挙が12.5%、2026年2月の衆議院選挙が7.4%でした。1,876市区町村のすべてで、2025年と2026年の得票率が2024年を上回っています。2025年から2026年にかけて得票率が下がったのは1,862市区町村、上がったのは14市区町村です。

地方紙の選挙取材担当者が管内の市町村で前回との違いを示すには、3回の選挙結果を同じ市区町村で並べる必要があります。比較できるのは、3回とも開票結果が収録されている1,876市区町村です。2025年の参議院選挙の開票結果が収録されていない16市区町村は含みません。得票率は、表にある政党の得票数の合計に占める参政党の得票数の割合です。1,876には政令指定都市の区が含まれます。

## 全国の得票率は、2024年の3.4%から2025年に12.5%、2026年に7.4%になった

使ったのは、総務省が公表する開票結果をもとに Queria が整えた `soumu.election.votes_by_area` です。開票区ごと・政党ごとの得票数を持ち、`election_type` が「比例代表」の行を使いました。開票区の `area_code` は標準地域コードと同じ5桁なので、政令指定都市は区ごとの値として扱えます。人口は令和7年国勢調査の `e_stat.census.population_and_households_by_city_2025` から、同じ `area_code` で結びました。

下の図は、1,876市区町村の得票数を合計した参政党の比例得票率です。得票数は2024年の衆議院選挙が182万1,121票、2025年の参議院選挙が722万7,600票、2026年の衆議院選挙が414万5,575票でした。

```spec title="参政党の比例得票率（1,876市区町村の合計）"
plot:
  - mark: barY
    data: { from: natl }
    x: election
    y: pct
    fill: "#3182bd"
    tip: true
    channels:
      得票数: votes
  - mark: text
    data: { from: natl }
    x: election
    y: pct
    text: label
    dy: -8
    fill: "#334155"
xDomain: ["2024年衆院選", "2025年参院選", "2026年衆院選"]
xLabel: null
yLabel: 比例代表の得票率（%）
yGrid: true
yZero: true
height: 320
```

衆議院選挙と参議院選挙は、有権者の数、投票率、立候補した政党の構成が違います。2025年から2026年への変化には、政党への支持の変化に加えて、選挙の種類の違いも含まれます。

## 参政党の得票率は、2026年も1,876市区町村のすべてで2024年を上回り、中央値は2024年の2.7倍だった

市区町村ごとの得票率を、2025年（横軸）と2026年（縦軸）で並べました。点線は2026年が2025年と同じ得票率になる位置で、点線より下にある市区町村は2026年に得票率が下がっています。1,862市区町村が点線より下にあります。

```spec title="市区町村別の参政党の比例得票率（2025年参院選と2026年衆院選）"
plot:
  - mark: line
    data:
      - { x: 0, y: 0 }
      - { x: 27, y: 27 }
    x: x
    y: y
    stroke: "#94a3b8"
    strokeWidth: 1
    strokeDasharray: "6,4"
  - mark: dot
    data: { from: scat }
    x: sh25
    y: sh26
    fill: "#3182bd"
    r: 2.5
    opacity: 0.5
    tip: true
    channels:
      area_name: area_name
xLabel: 2025年参院選の得票率（%）
xGrid: true
xDomain: [0, 27]
yLabel: 2026年衆院選の得票率（%）
yGrid: true
yDomain: [0, 27]
height: 440
```

市区町村ごとに2024年の得票率との比を取ると、中央値は2025年が4.2倍、2026年が2.7倍です。2024年の得票率が低い市区町村ほど、2026年の倍率は大きくなります（2024年の得票率と2026年の倍率の相関係数は-0.75）。倍率が大きいだけでは、2026年の得票率が高いとは言えません。

## 2025年に増えた得票率のうち、2026年にも増えたままだった分は中央値で49%で、人口の多い市区町村ほど低かった

2024年の得票率を基準にして、2025年に増えた分（2025年の得票率から2024年の得票率を引いた値）のうち、2026年の得票率が2024年を上回っていた分の割合を、ここでは「残った割合」と呼びます。2024年の得票率が3.0%、2025年が11.0%、2026年が7.0%なら、2025年に増えた8.0ポイントのうち4.0ポイントが2026年も増えたままで、残った割合は50%です。

1,876市区町村の残った割合の中央値は49%で、1,026市区町村が50%を下回っています。人口の規模で区切ると、人口が多い区分ほど残った割合が低くなります。

```spec title="2025年の上積みのうち2026年に残った割合（市区町村の中央値、人口規模別）"
plot:
  - mark: barY
    data: { from: bands }
    x: band
    y: kept_pct
    fill: "#3182bd"
    tip: true
    channels:
      市区町村数: n
  - mark: text
    data: { from: bands }
    x: band
    y: kept_pct
    text: label
    dy: -8
    fill: "#334155"
xDomain: ["1万人未満", "1万〜3万人", "3万〜10万人", "10万〜30万人", "30万人以上"]
xLabel: 人口（2025年国勢調査）
yLabel: 残った割合の中央値（%）
yGrid: true
yZero: true
height: 320
```

```spec
input: table
from: bands_t
```

人口1万人未満の564市町村では中央値が55.9%、30万人以上の66市区では38.7%でした。2026年の得票率の合計は区分によらず6.7%から7.7%の範囲にあります。2024年の得票率は人口の多い区分ほど高く（2.4%から3.7%）、基準が高いほど、2025年に増える幅が同じでも2026年に下がる幅は大きくなります。この表の差は、人口の違いだけでなく2024年の水準の違いも含みます。

## 2025年に得票率が15%以上だった人口10万人以上の32市区のうち、25市区は残った割合が50%を下回った

人口10万人以上の385市区の残った割合の中央値は42%です。2025年の得票率が高かった10市区には福岡市の区が4つ入り、残った割合は22%から33%でした。一方で、伊勢崎市（55%）、白山市（50%）、金沢市と熊本市南区（49%）、小松市（49%）は、2026年も10%以上です。

```spec
input: table
from: big
```

2025年の得票率が15%以上だった人口10万人以上の市区は32あり、そのうち25市区で、2025年に増えた分の半分以上が2026年には失われています。上の表の10市区のうち、伊勢崎市、白山市、金沢市、熊本市南区、小松市は、残った割合が49%から55%で、2026年の得票率も10%以上です。32市区の一覧を出すには、`muni` から人口10万人以上かつ `sh25` が15以上の行を取り出します。取材では、2025年の得票率が高い市区のうち、2026年も10%以上の市区と10%を下回った市区を分けて、地域の事情を確認する起点にできます。

## 自分の取材範囲で同じ比較を出す

記事の SQL は、`area_code` の先頭2桁（都道府県）や特定の市区町村コードで絞るだけで、取材範囲の市町村に置き換えられます。`party` の値を変えれば、ほかの政党の3回分の得票率も同じ形で出せます。`soumu.election.votes_by_area` は開票区（`counting_area`）ごとの得票数を持つので、市区町村より細かい単位の比較にも使えます。

- 選挙報道では、管内の市町村ごとに3回分の得票率を並べ、2025年から2026年に得票率が下がった市町村と、変わらなかった市町村を分けて取材先を選べます
- 選挙の解説記事では、管内と人口規模が近い市区町村の残った割合を並べ、管内の位置を示せます

Queria は開票結果を市区町村コード付きの1つの表に整えて公開しているため、[国政選挙の開票結果](/datasets/queria/soumu/election/votes_by_area)と[国勢調査の人口](/datasets/queria/e_stat/census/population_and_households_by_city_2025)を結んだ集計を、データの整形に時間を取られずに自分の地域で確かめられます。

## データの出典

本記事は、総務省が公表する[選挙関連資料の開票結果](https://www.soumu.go.jp/senkyo/senkyo_s/data/)（第50回・第51回衆議院議員総選挙、第27回参議院議員通常選挙）と、[令和7年国勢調査](https://www.stat.go.jp/data/kokusei/2025/index.html)の人口等基本集計を、2026年12月19日時点で集計しています。

```sql id=muni
SELECT v.area_code, c.area_name, c.population,
  v.tot24, v.s24, v.tot25, v.s25, v.tot26, v.s26,
  v.s24 * 100.0 / v.tot24 AS sh24, v.s25 * 100.0 / v.tot25 AS sh25, v.s26 * 100.0 / v.tot26 AS sh26,
  (v.s26 * 1.0 / v.tot26 - v.s24 * 1.0 / v.tot24) / (v.s25 * 1.0 / v.tot25 - v.s24 * 1.0 / v.tot24) AS kept
FROM (
  SELECT area_code,
    sum(votes) FILTER (WHERE election_id = 'shugiin50') AS tot24,
    sum(votes) FILTER (WHERE election_id = 'shugiin50' AND party = '参政党') AS s24,
    sum(votes) FILTER (WHERE election_id = 'sangiin27') AS tot25,
    sum(votes) FILTER (WHERE election_id = 'sangiin27' AND party = '参政党') AS s25,
    sum(votes) FILTER (WHERE election_id = 'shugiin51') AS tot26,
    sum(votes) FILTER (WHERE election_id = 'shugiin51' AND party = '参政党') AS s26
  FROM soumu.election.votes_by_area
  WHERE election_type = '比例代表'
  GROUP BY area_code
  HAVING count(DISTINCT election_id) = 3
) v
JOIN e_stat.census.population_and_households_by_city_2025 c
  ON c.area_code = v.area_code AND c.area_level IN ('city', 'ward', 'town_village')
```
```sql id=natl
SELECT election, pct, votes, n, format('{:.1f}%', pct) AS label FROM (
  SELECT '2024年衆院選' AS election, sum(s24) * 100.0 / sum(tot24) AS pct, sum(s24) AS votes, count(*) AS n FROM muni
  UNION ALL SELECT '2025年参院選', sum(s25) * 100.0 / sum(tot25), sum(s25), count(*) FROM muni
  UNION ALL SELECT '2026年衆院選', sum(s26) * 100.0 / sum(tot26), sum(s26), count(*) FROM muni
)
```
```sql id=moves
SELECT count(*) AS n,
  count_if(sh25 > sh24) AS up25, count_if(sh26 > sh24) AS above24, count_if(sh26 < sh25) AS down26,
  quantile_cont(sh25 / sh24, 0.5) AS med_ratio25, quantile_cont(sh26 / sh24, 0.5) AS med_ratio26,
  quantile_cont(kept, 0.5) AS med_kept, count_if(kept < 0.5) AS kept_under_half
FROM muni
```
```sql id=bands
SELECT CASE WHEN population < 10000 THEN '1万人未満' WHEN population < 30000 THEN '1万〜3万人' WHEN population < 100000 THEN '3万〜10万人'
  WHEN population < 300000 THEN '10万〜30万人' ELSE '30万人以上' END AS band,
  count(*) AS n,
  sum(s24) * 100.0 / sum(tot24) AS p24, sum(s25) * 100.0 / sum(tot25) AS p25, sum(s26) * 100.0 / sum(tot26) AS p26,
  quantile_cont(kept, 0.5) * 100 AS kept_pct,
  format('{:.1f}%', quantile_cont(kept, 0.5) * 100) AS label
FROM muni GROUP BY 1
```
```sql id=bands_t
SELECT band AS '人口', n AS '市区町村数', round(p24, 1) AS '2024年衆院選(%)', round(p25, 1) AS '2025年参院選(%)', round(p26, 1) AS '2026年衆院選(%)', round(kept_pct, 1) AS '残った割合の中央値(%)'
FROM bands ORDER BY CASE band WHEN '1万人未満' THEN 1 WHEN '1万〜3万人' THEN 2 WHEN '3万〜10万人' THEN 3 WHEN '10万〜30万人' THEN 4 ELSE 5 END
```
```sql id=scat
SELECT area_name, round(sh25, 2) AS sh25, round(sh26, 2) AS sh26 FROM muni
```
```sql id=big
SELECT area_name AS '市区町村', population AS '人口', round(sh24, 1) AS '2024年衆院選(%)', round(sh25, 1) AS '2025年参院選(%)', round(sh26, 1) AS '2026年衆院選(%)', round(kept * 100) AS '残った割合(%)'
FROM muni WHERE population >= 100000
ORDER BY sh25 DESC LIMIT 10
```
```sql id=big_ext
-- 人口10万人以上の385市区。2025年の得票率が15%以上の市区のうち、残った割合が50%を下回る数
SELECT count(*) AS n, quantile_cont(kept, 0.5) AS med_kept,
  count_if(sh25 >= 15) AS n15, count_if(sh25 >= 15 AND kept < 0.5) AS n15_low
FROM muni WHERE population >= 100000
```
```sql id=excluded
-- 2025年参院選の開票結果が収録されていない市区町村（2024年・2026年の衆院選にはある）
SELECT area_code, any_value(prefecture) AS prefecture, any_value(counting_area) AS name
FROM soumu.election.votes_by_area
WHERE election_type = '比例代表'
GROUP BY area_code
HAVING count(DISTINCT election_id) < 3
ORDER BY area_code
```
```sql id=corr
-- 2024年の得票率と、2026年の倍率（2026年 ÷ 2024年）の相関係数
SELECT corr(sh24, sh26 / sh24) AS r FROM muni
```
