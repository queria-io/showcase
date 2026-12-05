---
format: 2
title: 同じ病院で比べると、手術のある入院は2019年度の97.6%まで戻り、手術のない入院は88.9%のままです
description: 2016〜2023年度ずっとデータを出している2,612病院で、手術のない入院は2019年度から2023年度に11.1%減り、手術のある入院は2.4%の減少でした。199床以下の病院では手術のない入院が19.6%減っています。
publishedAt: 2026-12-05
author:
  name: UD
  url: https://udus.dev
tags:
  - DPC
  - 病院
  - 入院
  - 地域医療
  - 医療提供体制
datasets:
  - queria/mhlw
  - queria/lg_code
sources:
  - title: DPC導入の影響評価に係る調査「退院患者調査」（DPC評価分科会のページ）
    url: https://www.mhlw.go.jp/stf/shingi/shingi-chuo_128164.html
    publisher: 厚生労働省
agentHint: 自分の都道府県の病院について、2019年度と2023年度の手術のない入院患者数を主要診断群（MDC）別に並べて、減少率の大きい順に出して。病床数の区分でも分けて
socialAnnounce: |-
  2016〜2023年度ずっとデータを出している2,612病院で、手術のない入院は2019年度から2023年度に11.1%減り、手術のある入院は2.4%減でした。199床以下では手術のない入院が19.6%減です。

  病院の経営計画や地域医療構想の見直しに。
  Queriaは行政のオープンデータを業務で使える形に整えて公開しています
---

2016〜2023年度の8年間ずっと退院患者のデータを出している2,612病院で入院患者数を集計すると、2023年度の手術のある入院は2019年度の97.6%まで戻りました。手術のない入院は88.9%で、2019年度より11.1%少ないままです。病院の規模で分けると差が大きく、手術のない入院は199床以下の病院で19.6%減、600床以上の病院で6.4%減でした。

この記事では、厚生労働省が公表しているDPC（診断群分類包括評価）の退院患者調査を病院ごとに並べ、入院を手術の有無で分けて、2019年度と2023年度を比較します。データは、調査に参加した病院が年度ごとに提出した退院患者数です。

## 手術のない入院は2020年度に15.8%減り、2023年度も2019年度より11.1%少ない

このデータは、厚生労働省の退院患者調査（DPC）を Queria の `mhlw` データセットに収録したものです。2テーブルを使います。

| テーブル | 内容 |
|---|---|
| `dpc.hospital` | 病院の年度別の概要。所在地の市区町村コード、病床数、データを提出した月数（`months_submitted`） |
| `dpc.mdc_patients` | 病院 × 主要診断群（MDC、18区分）× 手術の有無（`has_surgery`）の退院患者数（`patients`） |

年度によって調査に参加する病院が増えるため、全参加病院の合計では増減を比較できません。ここでは、12か月分のデータを提出した年度が2016〜2023年度の8年すべてにそろう病院だけを集計します。同じ名称・同じ市区町村の病院が1年度に複数ある場合は除きます。該当するのは2,612病院で、途中で参加をやめた病院や名称・所在地が変わった病院は含みません。DPC に参加していない病院の入院は含まれないため、全国の入院全体の増減ではありません。`mdc_patients` は患者数が10未満の組み合わせを公表していないので、小さな病院では行が無い組み合わせがあります。

```spec title="入院患者数の推移（2019年度を100とした指数、2,612病院）"
plot:
  - mark: lineY
    data: { from: trend }
    x: fy
    y: idx
    stroke: kind
    strokeWidth: 2
    tip: true
  - mark: dot
    data: { from: trend }
    x: fy
    y: idx
    fill: kind
yLabel: 2019年度 = 100
xLabel: null
yDomain: [75, 105]
```

2016〜2019年度の入院患者数は、手術のある入院が97〜100、手術のない入院が100〜101の範囲で横ばいでした。2020年度に手術のない入院は84.2、手術のある入院は90.6に下がりました。その後、手術のある入院は2023年度に97.6まで戻りました。手術のない入院は2022年度の81.5から2023年度に88.9へ上がりましたが、2019年度の水準には戻っていません。

2019年度と2023年度の患者数は次のとおりです。

```spec
input: table
from: change
columns: [kind, p19, p23, chg, hospitals]
```

## 手術のない入院が減った幅は、小さな病院ほど大きい

病院を2023年度の病床数で4つに分けて、2019年度から2023年度の増減率を比較します。病床数は `dpc.hospital` の `total_beds`（医療保険の対象となる病床の総数）の2023年度の値で、2019年度から病床数が変わった病院も2023年度の区分に入れています。

```spec title="病床数の区分別の入院患者数の増減率（2019年度から2023年度、%）"
plot:
  - mark: barY
    data: { from: size }
    fx: sz
    x: kind
    y: chg
    fill: kind
    tip: true
  - mark: ruleY
    y: 0
xLabel: null
yLabel: 増減率（%）
```

手術のない入院は、199床以下で19.6%、200〜399床で12.8%、400〜599床で8.3%、600床以上で6.4%減っています。手術のある入院は、400床以上では0.2%増から1.1%減にとどまり、199床以下は6.2%減、200〜399床は4.5%減でした。

小さな病院では、患者数が10未満になった組み合わせが公表されなくなるため、減少が実際より大きく出ます。患者数が両年度とも公表されている組み合わせだけで集計しても、手術のない入院は199床以下で17.0%減、600床以上で5.9%減で、規模による差は変わりません。

```spec
input: table
from: size_both
columns: [sz, kind, chg]
```

## 診療領域では、耳鼻咽喉科・皮膚・循環器の手術のない入院が減った

主要診断群（MDC）は、入院の主な病名を18の領域に分けた区分です。2019年度の患者数が2万人以上ある領域だけを、手術のない入院の減少が大きい順に並べました。

```spec title="手術のない入院患者数の増減率（診断群別、2019年度から2023年度、%）"
plot:
  - mark: barX
    data: { from: mdc_ns }
    x: chg
    y: mdc_name
    fill: dir
    sort: { y: x }
    tip: true
  - mark: ruleX
    x: 0
yLabel: null
xLabel: 増減率（%）
marginLeft: 240
height: 420
```

手術のある入院は次のとおりです。

```spec title="手術のある入院患者数の増減率（診断群別、2019年度から2023年度、%）"
plot:
  - mark: barX
    data: { from: mdc_s }
    x: chg
    y: mdc_name
    fill: dir
    sort: { y: x }
    tip: true
  - mark: ruleX
    x: 0
yLabel: null
xLabel: 増減率（%）
marginLeft: 240
height: 420
```

手術のない入院は、耳鼻咽喉科系疾患が21.2%減、皮膚・皮下組織の疾患が20.6%減、循環器系疾患が15.5%減でした。2019年度の患者数が最も多い呼吸器系疾患は11.8%減、次に多い消化器系疾患は13.7%減です。手術のない入院が増えたのは、血液・造血器・免疫臓器の疾患（4.3%増）と「その他」（18.7%増）だけです。

手術のある入院で目立つのは、眼科系疾患の15.2%減です。筋骨格系疾患は7.4%増、乳房の疾患は6.3%増、外傷・熱傷・中毒は4.2%増でした。

## 手術のない入院の減少は、47都道府県すべてで起きている

手術のない入院の2019年度から2023年度の減少率を、病院の所在地の都道府県別に集計しました。色が濃いほど減少が大きい県です。

```spec title="手術のない入院患者数の減少率（2019年度から2023年度、%）"
map:
  - mark: area
    data: { from: pref }
    area: prefecture
    code: prefecture_code
    fill: drop_pct
    label: prefecture
    name: 減少率（%）
```

減少率が最も大きいのは沖縄県の20.3%、福島県の17.8%、長崎県の17.2%です。最も小さいのは佐賀県の5.1%、山口県の6.2%、島根県の7.1%でした。手術のある入院は、47都道府県のうち38都道府県で減り、9都道府県で増えました。

```spec
input: table
from: pref_counts
columns: [surg_down, surg_up, nonsurg_down]
```


## 使い方

- 病院の経営企画: 自院の手術のない入院の2019年度から2023年度の増減率を、同じ病床数の区分の増減率（上の図の値）と比較できます。自院が区分の平均より大きく減っていれば、診断群別の図で減った領域を確認します
- 地域医療構想や医療計画の担当: `dpc.hospital` の `city_code` で圏域内の病院に絞り、手術のない入院が戻っていない診療領域を確認できます
- 病床機能の見直し: `dpc.hospital` には回復期リハビリテーション病床（`rehabilitation_beds`）と地域包括ケア病床（`community_care_beds`）の数があり、手術のない入院が減った病院の病床の内訳を調べられます

## データの出典

本記事は厚生労働省の [DPC導入の影響評価に係る調査（退院患者調査）](https://www.mhlw.go.jp/stf/shingi/shingi-chuo_128164.html) を、2016〜2023年度の分について2026-12-05時点で集計しています。年度は4月から翌年3月までに退院した患者の集計です。

集計に使ったテーブルは、Queria の [DPC 退院患者数のテーブル](/datasets/queria/mhlw/dpc/mdc_patients) と [病院の概要のテーブル](/datasets/queria/mhlw/dpc/hospital) です。

```sql id=panel
WITH h AS (
  SELECT fiscal_year, notification_number, prefecture_code, total_beds,
         hospital_name || '/' || city_code AS k
  FROM mhlw.dpc.hospital
  WHERE months_submitted = 12
),
dup AS (SELECT k, fiscal_year FROM h GROUP BY k, fiscal_year HAVING COUNT(*) > 1),
keep AS (
  SELECT k FROM h WHERE k NOT IN (SELECT k FROM dup)
  GROUP BY k HAVING COUNT(DISTINCT fiscal_year) = 8
)
SELECT h.k, h.prefecture_code, h.fiscal_year,
       MAX(CASE WHEN h.fiscal_year = 2023 THEN h.total_beds END) OVER (PARTITION BY h.k) AS beds_2023,
       m.mdc_name, m.has_surgery, m.patients
FROM mhlw.dpc.mdc_patients m
JOIN h USING (fiscal_year, notification_number)
WHERE h.k IN (SELECT k FROM keep)
```

```sql id=trend
-- 手術の有無ごとの年度別患者数と、2019年度を100とした指数
SELECT make_date(fiscal_year, 4, 1) AS fy, fiscal_year,
       CASE WHEN has_surgery THEN '手術あり' ELSE '手術なし' END AS kind,
       SUM(patients) AS patients,
       100.0 * SUM(patients) / SUM(SUM(patients)) FILTER (WHERE fiscal_year = 2019) OVER (PARTITION BY has_surgery) AS idx
FROM panel
GROUP BY fiscal_year, has_surgery
ORDER BY kind, fiscal_year
```

```sql id=change
SELECT CASE WHEN has_surgery THEN '手術あり' ELSE '手術なし' END AS kind,
       SUM(patients) FILTER (WHERE fiscal_year = 2019) AS p19,
       SUM(patients) FILTER (WHERE fiscal_year = 2023) AS p23,
       ROUND(100.0 * (SUM(patients) FILTER (WHERE fiscal_year = 2023) - SUM(patients) FILTER (WHERE fiscal_year = 2019))
             / SUM(patients) FILTER (WHERE fiscal_year = 2019), 1) AS chg,
       (SELECT COUNT(DISTINCT k) FROM panel) AS hospitals
FROM panel
GROUP BY has_surgery
ORDER BY kind
```

```sql id=size
SELECT sz, kind, COUNT(DISTINCT k) AS hospitals,
       ROUND(100.0 * (SUM(p23) - SUM(p19)) / SUM(p19), 1) AS chg
FROM (
  SELECT k, has_surgery,
         CASE WHEN has_surgery THEN '手術あり' ELSE '手術なし' END AS kind,
         CASE WHEN MAX(beds_2023) < 200 THEN '199床以下'
              WHEN MAX(beds_2023) < 400 THEN '200〜399床'
              WHEN MAX(beds_2023) < 600 THEN '400〜599床'
              ELSE '600床以上' END AS sz,
         SUM(patients) FILTER (WHERE fiscal_year = 2019) AS p19,
         SUM(patients) FILTER (WHERE fiscal_year = 2023) AS p23
  FROM panel
  GROUP BY k, has_surgery
)
GROUP BY sz, kind
ORDER BY kind, sz
```

```sql id=size_both
-- 病院 × 診断群 × 手術の有無の組み合わせが2019年度と2023年度の両方で公表されているものだけ
SELECT sz, kind,
       ROUND(100.0 * (SUM(p23) - SUM(p19)) / SUM(p19), 1) AS chg
FROM (
  SELECT k, mdc_name, has_surgery,
         CASE WHEN has_surgery THEN '手術あり' ELSE '手術なし' END AS kind,
         CASE WHEN MAX(beds_2023) < 200 THEN '199床以下'
              WHEN MAX(beds_2023) < 400 THEN '200〜399床'
              WHEN MAX(beds_2023) < 600 THEN '400〜599床'
              ELSE '600床以上' END AS sz,
         SUM(patients) FILTER (WHERE fiscal_year = 2019) AS p19,
         SUM(patients) FILTER (WHERE fiscal_year = 2023) AS p23
  FROM panel
  WHERE fiscal_year IN (2019, 2023)
  GROUP BY k, mdc_name, has_surgery
  HAVING COUNT(*) = 2
)
GROUP BY sz, kind
ORDER BY kind, sz
```

```sql id=mdc
-- 2019年度の患者数が2万人以上の診断群 × 手術の有無
SELECT mdc_name,
       CASE WHEN has_surgery THEN '手術あり' ELSE '手術なし' END AS kind,
       SUM(patients) FILTER (WHERE fiscal_year = 2019) AS p19,
       ROUND(100.0 * (SUM(patients) FILTER (WHERE fiscal_year = 2023) - SUM(patients) FILTER (WHERE fiscal_year = 2019))
             / SUM(patients) FILTER (WHERE fiscal_year = 2019), 1) AS chg
FROM panel
GROUP BY mdc_name, has_surgery
HAVING SUM(patients) FILTER (WHERE fiscal_year = 2019) >= 20000
```

```sql id=mdc_ns
SELECT mdc_name, p19, chg, CASE WHEN chg < 0 THEN '減少' ELSE '増加' END AS dir
FROM mdc WHERE kind = '手術なし'
```

```sql id=mdc_s
SELECT mdc_name, p19, chg, CASE WHEN chg < 0 THEN '減少' ELSE '増加' END AS dir
FROM mdc WHERE kind = '手術あり'
```

```sql id=pref
SELECT p.prefecture_code, l.prefecture,
       -ROUND(100.0 * (SUM(patients) FILTER (WHERE fiscal_year = 2023 AND NOT has_surgery) - SUM(patients) FILTER (WHERE fiscal_year = 2019 AND NOT has_surgery))
              / SUM(patients) FILTER (WHERE fiscal_year = 2019 AND NOT has_surgery), 1) AS drop_pct,
       -ROUND(100.0 * (SUM(patients) FILTER (WHERE fiscal_year = 2023 AND has_surgery) - SUM(patients) FILTER (WHERE fiscal_year = 2019 AND has_surgery))
              / SUM(patients) FILTER (WHERE fiscal_year = 2019 AND has_surgery), 1) AS drop_surg
FROM panel p
JOIN lg_code.main.mart_lg_code l ON l.pref_code = p.prefecture_code AND l.code_type = 'prefecture'
GROUP BY p.prefecture_code, l.prefecture
```

```sql id=pref_counts
-- 手術のある入院が減った・増えた都道府県の数と、手術のない入院が減った都道府県の数
SELECT COUNT(*) FILTER (WHERE drop_surg > 0) AS surg_down,
       COUNT(*) FILTER (WHERE drop_surg < 0) AS surg_up,
       COUNT(*) FILTER (WHERE drop_pct > 0) AS nonsurg_down
FROM pref
```
