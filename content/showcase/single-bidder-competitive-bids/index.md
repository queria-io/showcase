---
title: 国の一般競争入札は半数が応札1社で、その落札率の中央値は98%。翌年度のシートにも半数は同じ会社が載る
description: 国の予算事業のレビューシートに載る一般競争契約15,794件のうち、入札者が1者だけの契約は50.0%でした。落札率（落札額が予定価格の何%か）の中央値は97.8%で、3者以上の契約より12.0ポイント高くなっています。
ogDescription: 一般競争契約15,794件の50.0%は入札者が1者で、落札率の中央値は97.8%（3者以上は85.8%）でした。
publishedAt: 2026-12-13
author:
  name: UD
  url: https://udus.dev
tags:
  - 政府調達
  - 官公需
  - 入札
datasets:
  - queria/rssystem as rssystem
sources:
  - title: 行政事業レビュー見える化サイト（レビューシートの全データ）
    url: https://rssystem.go.jp/download-csv
    publisher: 内閣官房行政改革推進本部事務局
agentHint: 一般競争契約のうち入札者が1者だった契約を、環境省や国土交通省などの所管府省庁ごとに契約金額の大きい順で出して。同じ事業の2025年度と2026年度のシートで、同じ受注者が1者応札だった契約も調べて
socialAnnounce: |-
  国の予算事業のレビューシートに載る一般競争契約15,794件を集計しました。

  半数の契約は入札者が1者で、落札率（落札額が予定価格の何%か）の中央値は97.8%。3者以上が入札した契約では85.8%でした。国の入札への参加を検討する企業の営業・事業開発に。
  Queriaは行政のオープンデータを業務で使える形に整えて公開しています。
---

国の予算事業のレビューシート（2026年度分）に載る一般競争契約15,794件のうち、入札者が1者だけだった契約は7,898件で、50.0%でした。1者だけが入札した契約の落札率（落札額が予定価格の何%か）の中央値は97.8%で、3者以上が入札した契約の85.8%より12.0ポイント高くなっています。2025年度シートで1者応札だった契約（事業と受注者の組）のうち、翌2026年度シートの同じ事業にも同じ受注者の一般競争契約が載っていた割合は49.5%で、3者以上の契約の31.0%を上回ります。

使ったのは、内閣官房行政改革推進本部事務局が公開する[行政事業レビュー見える化サイト](https://rssystem.go.jp/download-csv)の全データです。Queriaでは `rssystem` として公開していて、事業の一覧（`review.projects`）と、事業ごとの支出先と契約（`review.expenditures`）を結合して使います。ここでいう一般競争契約は、契約方式が「一般競争契約（最低価格）」と「一般競争契約（総合評価）」の契約で、指名競争・随意契約・補助金等交付は含みません。契約を「その他」にまとめた行を除き、入札者数（`bidder_count`）が記入されている契約だけを対象にします。2026年度シートでは、一般競争契約15,818件のうち15,794件（99.8%）に記入があります。シートの年度は2024〜2026年度の3回分です。

```sql id=bids
-- 一般競争契約のうち、入札者数が記入されている契約（1行1契約）
SELECT
  e.review_year,
  e.project_id,
  p.ministry,
  e.bidder_count,
  CASE WHEN e.bidder_count = 1 THEN '1者' WHEN e.bidder_count = 2 THEN '2者' ELSE '3者以上' END AS grp,
  e.winning_bid_rate,
  e.amount,
  e.other_suppliers,
  e.block_number,
  COALESCE(NULLIF(e.legal_entity_number, '9999999999999'), e.supplier_name) AS supplier_key
FROM rssystem.review.expenditures e
JOIN rssystem.review.projects p
  ON p.review_year = e.review_year AND p.project_id = e.project_id
WHERE e.contract_method LIKE '一般競争契約%'
  AND e.other_contracts = false
  AND e.bidder_count >= 1
```

## 一般競争契約の半数は、入札者が1者だけだった

入札者数を1者・2者・3者以上の3区分にして、シートの年度ごとに契約件数の割合を集計しました。

```sql id=dist
-- 入札者数の区分ごとの契約件数と金額（シート年度別）
SELECT
  review_year || '年度シート' AS sheet,
  grp,
  COUNT(*) AS n,
  SUM(COUNT(*)) OVER (PARTITION BY review_year) AS total,
  ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (PARTITION BY review_year), 1) AS pct,
  ROUND(SUM(amount) / 1e8) AS amount_oku,
  ROUND(100.0 * SUM(amount) / SUM(SUM(amount)) OVER (PARTITION BY review_year), 1) AS amount_pct
FROM bids
GROUP BY review_year, grp
ORDER BY review_year, grp
```

```sql id=dist_t
SELECT sheet AS 'シート', grp AS '入札者数', n AS '契約件数', total AS 'シートの一般競争契約', pct AS '件数の割合(%)', amount_oku AS '契約金額(億円)', amount_pct AS '金額の割合(%)' FROM dist
```

```spec
input: table
from: dist_t
```

1者応札の割合は2024年度シートで49.8%、2025年度で49.5%、2026年度で50.0%です。3年間ほぼ変わっていません。契約金額で見ると、2026年度シートでは1者応札の契約が9,446億円で、一般競争契約の金額の45.4%を占めます。

```spec title="一般競争契約の入札者数の内訳（件数の割合）"
plot:
  - mark: barX
    data: { from: dist }
    x: pct
    y: sheet
    fill: grp
    tip: true
  - legend: color
colorDomain: ["1者", "2者", "3者以上"]
colorRange: ["#3182bd", "#9ecae1", "#cbd5e1"]
colorLabel: null
xLabel: 契約件数に占める割合（%）
xGrid: true
xZero: true
yLabel: null
height: 200
```

## 1者応札の割合は、所管する府省庁によって23%から73%まで開く

2026年度シートで一般競争契約が100件以上ある26の府省庁について、1者応札の割合を集計しました。

```sql id=ministry
-- 2026年度シートで、一般競争契約が100件以上ある府省庁の1者応札の割合
SELECT
  ministry,
  COUNT(*) AS n,
  SUM(CASE WHEN bidder_count = 1 THEN 1 ELSE 0 END) AS one_bid,
  ROUND(100.0 * SUM(CASE WHEN bidder_count = 1 THEN 1 ELSE 0 END) / COUNT(*), 1) AS pct
FROM bids
WHERE review_year = 2026
GROUP BY ministry
HAVING COUNT(*) >= 100
ORDER BY pct DESC, ministry
```

```spec title="府省庁別の1者応札の割合（2026年度シート）"
plot:
  - mark: barX
    data: { from: ministry }
    x: pct
    y: ministry
    sort: { y: "-x" }
    fill: "#3182bd"
    tip: true
    channels:
      契約件数: n
      1者応札: one_bid
xLabel: 一般競争契約のうち1者応札の割合（%）
xGrid: true
xZero: true
yLabel: null
marginLeft: 170
height: 640
```

最も高いのは原子力規制委員会の72.7%（271件中197件）、次いで観光庁の71.4%、環境省の69.0%（1,097件中757件）です。最も低いのは消費者庁の23.2%（177件中41件）で、国税庁の24.6%、特許庁の25.9%が続きます。契約件数が多い防衛省は50.3%（1,919件中966件）、国土交通省は54.6%（1,644件中897件）でした。府省庁の差には、所管する事業の性質（専門性の高い調査や機器の保守など）の違いも含まれると考えられます。

## 1者応札の契約は落札率の中央値が97.8%で、3者以上より12.0ポイント高い

落札率は、落札額が国の定めた予定価格の何%かを表す値で、`winning_bid_rate` に入っています。シートの値のまま、0%を超え100%以下で記入されている契約だけを使います。2026年度シートでは、入札者数が記入された15,794件のうち11,743件（74.4%）が該当します。契約方式は最低価格と総合評価の両方を含み、事業の性質も契約ごとに違うため、次の比較は原因を示すものではありません。

```sql id=notes
-- 2026年度シートの一般競争契約のうち、入札者数・落札率が記入されている契約
SELECT
  COUNT(*) AS contracts,
  SUM(CASE WHEN bidder_count >= 1 THEN 1 ELSE 0 END) AS with_bidders,
  SUM(CASE WHEN bidder_count >= 1 AND winning_bid_rate > 0 AND winning_bid_rate <= 100 THEN 1 ELSE 0 END) AS with_rate
FROM rssystem.review.expenditures
WHERE review_year = 2026
  AND contract_method LIKE '一般競争契約%'
  AND other_contracts = false
```

```sql id=notes_t
SELECT contracts AS '一般競争契約', with_bidders AS '入札者数が記入された契約', with_rate AS '落札率も記入された契約' FROM notes
```

```spec
input: table
from: notes_t
```

```sql id=rate
-- 落札率が0%超100%以下で記入されている契約の落札率の中央値
SELECT
  review_year || '年度シート' AS sheet,
  grp,
  COUNT(*) AS n,
  ROUND(MEDIAN(winning_bid_rate), 1) AS median_rate,
  ROUND(AVG(winning_bid_rate), 1) AS avg_rate
FROM bids
WHERE winning_bid_rate > 0 AND winning_bid_rate <= 100
GROUP BY review_year, grp
ORDER BY review_year, grp
```

```sql id=rate_t
SELECT sheet AS 'シート', grp AS '入札者数', n AS '落札率が記入された契約', median_rate AS '落札率の中央値(%)', avg_rate AS '落札率の平均(%)' FROM rate
```

```spec
input: table
from: rate_t
```

```sql id=rate90
-- 落札率が90%以下の契約の割合（入札者数の区分別、2026年度シート）
SELECT
  grp,
  COUNT(*) AS n,
  SUM(CASE WHEN winning_bid_rate <= 90 THEN 1 ELSE 0 END) AS le90,
  ROUND(100.0 * SUM(CASE WHEN winning_bid_rate <= 90 THEN 1 ELSE 0 END) / COUNT(*), 1) AS pct
FROM bids
WHERE review_year = 2026 AND winning_bid_rate > 0 AND winning_bid_rate <= 100
GROUP BY grp
ORDER BY grp
```

```spec title="入札者数別の落札率の中央値"
plot:
  - mark: barY
    data: { from: rate }
    x: sheet
    y: median_rate
    fx: grp
    fill: sheet
    tip: true
  - legend: color
xAxis: null
xLabel: null
colorLabel: null
fxLabel: 入札者数
yLabel: 落札率の中央値（%）
yGrid: true
yZero: true
height: 320
```

2026年度シートの落札率の中央値は、1者応札で97.8%、2者で90.6%、3者以上で85.8%です。平均でも93.5%、85.0%、79.3%と同じ順に低くなります。2024年度シートでは1者が97.6%、3者以上が87.5%、2025年度シートでは97.4%と87.1%で、3年とも、1者応札の契約の中央値は3者以上の契約より10ポイント以上高い値でした。落札率が90%以下の契約の割合は、2026年度シートで1者応札が20.3%（5,669件中1,148件）、3者以上が56.9%（3,205件中1,823件）です。

## 1者応札だった契約は、翌年度のシートにも約半数は同じ会社が載る

同じ事業の翌年度のシートに、同じ受注者の一般競争契約が載っているかを調べました。受注者は法人番号で、法人番号が無ければ名称で同一かを判定します。「事業と受注者の組」を1件とし、組ごとに入札者数が最も少なかった契約の区分で分けています。支出先を「その他」にまとめた契約は除いています。翌年のシートに載っていない組には、事業や契約が終わった場合と、受注者が替わった場合の両方が含まれます。

```sql id=repeat
-- 同じ事業の翌年度のシートに、同じ受注者の一般競争契約が載っている割合
WITH c AS (
  SELECT review_year, project_id, supplier_key, grp, MIN(bidder_count) AS b, SUM(amount) AS amt
  FROM bids
  WHERE other_suppliers = false
  GROUP BY review_year, project_id, supplier_key, grp
), c1 AS (
  SELECT review_year, project_id, supplier_key, MIN(b) AS b, SUM(amt) AS amt FROM c GROUP BY review_year, project_id, supplier_key
)
SELECT
  a.review_year || '→' || (a.review_year + 1) AS pair,
  CASE WHEN a.b = 1 THEN '1者' WHEN a.b = 2 THEN '2者' ELSE '3者以上' END AS grp,
  COUNT(*) AS n,
  COUNT(nx.supplier_key) AS again,
  ROUND(100.0 * COUNT(nx.supplier_key) / COUNT(*), 1) AS pct,
  SUM(CASE WHEN nx.b = 1 THEN 1 ELSE 0 END) AS again_one,
  SUM(CASE WHEN nx.amt = a.amt THEN 1 ELSE 0 END) AS same_amount
FROM c1 a
LEFT JOIN c1 nx
  ON nx.project_id = a.project_id AND nx.supplier_key = a.supplier_key AND nx.review_year = a.review_year + 1
WHERE a.review_year IN (2024, 2025)
GROUP BY ALL
ORDER BY pair, grp
```

```sql id=repeat_t
SELECT pair AS 'シートの組', grp AS '入札者数', n AS '事業と受注者の組', again AS '翌年も載った組', pct AS '翌年も載った割合(%)', again_one AS 'うち翌年も1者応札', same_amount AS '金額が前年と同じ組' FROM repeat
```

```spec
input: table
from: repeat_t
```

```spec title="翌年度のシートにも同じ受注者が載った割合"
plot:
  - mark: barY
    data: { from: repeat }
    x: pair
    y: pct
    fx: grp
    fill: pair
    tip: true
  - legend: color
xAxis: null
xLabel: null
colorLabel: null
fxLabel: 入札者数
yLabel: 翌年度のシートにも載った割合（%）
yGrid: true
yZero: true
height: 320
```

2025年度から2026年度のシートでは、1者応札だった5,420組のうち2,685組（49.5%）が翌年も載っています。2者は39.9%、3者以上は31.0%（2,740組中850組）です。2024年度から2025年度でも、1者52.4%、2者40.3%、3者以上31.8%と同じ順でした。

翌年も載った組のうち、翌年も1者応札だった割合は、2025年度から2026年度の1者応札の組で86.8%（2,685組中2,330組）、3者以上の組で16.5%（850組中140組）です。前年と契約金額の合計が同じだった組は、1者応札の組で103組（翌年も載った2,685組の3.8%）で、ほとんどの組は前年と金額が違います。

## 国の入札に参加を検討する担当者は、自社の領域の1者応札の契約を一覧にできる

国の一般競争入札への参加を検討している企業の営業・事業開発の担当者は、自社の事業に近い府省庁で1者応札の契約を事業ごとに一覧にし、その事業のレビューシートで契約の内容を確認できます。1者応札が多い府省庁（環境省69.0%、文部科学省60.5%、デジタル庁59.4%など）は、一覧に挙がる事業が多くなります。

落札率が低い契約の割合は、1者応札で20.3%、3者以上で56.9%でした。3者以上が入札した契約では、予定価格より1割以上低い額で決まる契約が過半数（56.9%）を占めます。これは入札額を検討するときの参考値の1つです。予定価格が公開されていない契約には使えません。

次のSQLは、2026年度シートで環境省の一般競争契約のうち1者応札だった契約を、事業ごとに金額の大きい順に集計します。所管府省庁を書き換えると、ほかの領域でも使えます。

```sql
SELECT p.ministry, p.project_name, COUNT(*) AS contracts, SUM(e.amount) AS amount
FROM rssystem.review.expenditures e
JOIN rssystem.review.projects p USING (review_year, project_id)
WHERE e.review_year = 2026
  AND e.contract_method LIKE '一般競争契約%'
  AND e.bidder_count = 1
  AND p.ministry = '環境省'
GROUP BY p.ministry, p.project_name
ORDER BY amount DESC
LIMIT 20
```

## データの出典

本記事は内閣官房行政改革推進本部事務局の[行政事業レビュー見える化サイト](https://rssystem.go.jp/download-csv)で公開されるレビューシートのデータを、2026年12月13日時点で集計しています。入札者数と落札率はシートに記入された値のままです。

国の入札の競争状況は、契約を一件ずつ追っているだけでは全体が分かりません。Queriaは行政事業レビューのデータを、列名・単位を揃え、事業・支出先・契約の表として公開しています。本記事で使った[支出先と契約のテーブル](/datasets/queria/rssystem/review/expenditures)と[事業のテーブル](/datasets/queria/rssystem/review/projects)では、`bidder_count`（入札者数）と `winning_bid_rate`（落札率）の列で契約を絞り込み、自社の事業領域に近い契約を同じ条件で比較できます。
