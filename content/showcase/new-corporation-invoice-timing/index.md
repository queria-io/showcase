---
title: 新設の株式会社は44.8%が設立時にインボイスへ登録し、設立後に登録した会社の18.9%は指定から24か月目に登録する
description: 2023年11月から2024年9月に法人番号が指定された株式会社を、2026年11月末までの登録年月日の有無で集計しました。法人番号の指定日から30日以内の登録は44.8%、未登録は35.9%で、設立後に登録した会社の18.9%は指定日の月から24か月目に登録しています。合同会社は設立時の登録が24.7%、未登録が61.7%、設立後に登録した会社のうち24か月目の割合が18.2%です。
publishedAt: 2026-12-09
author:
  name: UD
  url: https://udus.dev
tags:
  - インボイス
  - 法人
  - 経理
  - 取引先管理
datasets:
  - queria/houjin_bangou@01a2a559-1c73-717f-b502-1871a34233dc
  - queria/invoice_issuers@01a2a6af-ad80-7fae-b677-33da9f2542ab
sources:
  - title: 国税庁適格請求書発行事業者公表サイト
    url: https://www.invoice-kohyo.nta.go.jp/
    publisher: 国税庁
  - title: 国税庁法人番号公表サイト
    url: https://www.houjin-bangou.nta.go.jp/
    publisher: 国税庁
agentHint: 合同会社について、設立から何か月目に登録した会社が多いかを、法人番号の指定月ごとに分けて出して。株式会社と同じ24か月目の山があるか見て
socialAnnounce: |
  新設の株式会社のインボイス登録を集計しました。44.8%が法人番号の指定から30日以内に登録し、設立後に登録した会社の18.9%は指定の月から24か月目でした。

  新しい取引先の登録番号の確認に。
  Queriaは行政のオープンデータを業務で使える形に整えて公開しています。
---

2023年11月から2024年9月に法人番号が指定された株式会社89,678社のうち、44.8%は設立時にインボイス（適格請求書発行事業者）へ登録していました。2026年11月末まで登録していない会社は35.9%です。設立後に登録した会社の登録日は、設立から24か月目に集中していて、その月の3,286社は、13〜22か月目の月平均399社の8.2倍です。合同会社は設立時の登録が24.7%、未登録が61.7%で、24か月目の山は株式会社と同じ形です。

新しく取引を始める会社から請求書を受け取る経理・購買の担当者は、新設の株式会社は、設立時に登録した会社が44.8%、2026年11月末まで登録していない会社が35.9%で、取引先ごとに登録の有無が分かれます。国税庁の[適格請求書発行事業者公表サイト](https://www.invoice-kohyo.nta.go.jp/)の全件データと[法人番号公表サイト](https://www.houjin-bangou.nta.go.jp/)の全件データを法人番号で結合し、新設法人が登録した時期を集計しました。

## 新設の株式会社の44.8%は設立時に登録し、35.9%は2026年11月末まで登録していない

使うのは、法人番号のデータ（`houjin_bangou.legal_entities.legal_entity_numbers`）と、適格請求書発行事業者のデータ（`invoice_issuers.invoices.issuers`）です。インボイスの登録番号は、法人では「T」に法人番号をつけた番号なので、法人番号で結合できます。法人番号のデータからは法人種別（`kind`）と法人番号の指定日（`assignment_date`）を、登録のデータからは登録年月日（`registration_date`）を使います。

| コード | 法人種別 |
| ------ | -------- |
| 301    | 株式会社 |
| 305    | 合同会社 |

集計の対象は、法人番号の指定日が2023年11月1日から2024年9月30日までの株式会社と合同会社です。対象の会社は、現在までに登記記録が閉鎖された法人と、合併・削除された法人を含みません。そのため、未登録の割合は、2026年11月末まで存続している会社に対する割合です。指定日を設立の時期とみなして、登録年月日が指定日から30日以内（指定日より前を含む）の会社を「設立時に登録」、それより後の会社を「設立後に登録」とします。「登録した」は、2026年11月末までに登録年月日がある会社で、のちに失効・取消になった会社を含みます。登録は任意なので、未登録の会社には登録しない会社が含まれます。観測は2026年11月末までで、最も遅く指定された会社でも26か月が過ぎています。設立後の登録の月数は、最も早く指定された会社で36か月目まで観測できます。

```sql id=cohort
-- 法人番号の指定日が2023-11-01〜2024-09-30 の株式会社・合同会社を1社1行にする。
-- cm は指定日の月、d は指定日から最初の登録年月日までの日数、m は指定日の月から登録日の月までの月数。未登録は NULL
WITH h AS (
  SELECT DISTINCT ON (legal_entity_number) legal_entity_number, kind, assignment_date, process
  FROM houjin_bangou.legal_entities.legal_entity_numbers
  ORDER BY legal_entity_number, update_date DESC, seq DESC
), i AS (
  SELECT legal_entity_number, min(registration_date) AS rd
  FROM invoice_issuers.invoices.issuers
  WHERE entity_type = 'corporation' AND legal_entity_number IS NOT NULL
  GROUP BY 1
)
SELECT CASE h.kind WHEN '301' THEN '株式会社' ELSE '合同会社' END AS kind_name,
  strftime(h.assignment_date, '%Y-%m') AS cm,
  date_diff('day', h.assignment_date, i.rd) AS d,
  date_diff('month', h.assignment_date, i.rd) AS m
FROM h LEFT JOIN i USING (legal_entity_number)
WHERE h.kind IN ('301', '305') AND h.process NOT IN ('71', '72', '81')
  AND h.assignment_date BETWEEN DATE '2023-11-01' AND DATE '2024-09-30'
```

```sql id=status
-- 法人種別ごとの、登録した時期の内訳
SELECT kind_name, bucket, ord, count(*) AS n,
  ROUND(count(*) * 100.0 / SUM(count(*)) OVER (PARTITION BY kind_name), 1) AS pct
FROM (
  SELECT kind_name,
    CASE WHEN d IS NULL THEN '未登録' WHEN d <= 30 THEN '設立時' WHEN m <= 11 THEN '1〜11か月目'
      WHEN m <= 22 THEN '12〜22か月目' ELSE '23か月目以降' END AS bucket,
    CASE WHEN d IS NULL THEN 5 WHEN d <= 30 THEN 1 WHEN m <= 11 THEN 2 WHEN m <= 22 THEN 3 ELSE 4 END AS ord
  FROM cohort
)
GROUP BY kind_name, bucket, ord
ORDER BY kind_name DESC, ord
```

```sql id=status_table
-- 表: 法人種別ごとの社数と、登録した時期の割合（%）
SELECT kind_name AS "法人種別", sum(n) AS "社数",
  max(pct) FILTER (WHERE bucket = '設立時') AS "設立時",
  max(pct) FILTER (WHERE bucket = '1〜11か月目') AS "1〜11か月目",
  max(pct) FILTER (WHERE bucket = '12〜22か月目') AS "12〜22か月目",
  max(pct) FILTER (WHERE bucket = '23か月目以降') AS "23か月目以降",
  max(pct) FILTER (WHERE bucket = '未登録') AS "未登録"
FROM status GROUP BY kind_name ORDER BY kind_name DESC
```

登録した時期の内訳です。

```spec title="新設法人がインボイスに登録した時期の内訳"
{
  "plot": [
    {
      "mark": "barX",
      "data": { "from": "status" },
      "x": "pct",
      "y": "kind_name",
      "fill": "bucket",
      "tip": true
    },
    { "legend": "color" }
  ],
  "colorDomain": ["設立時", "1〜11か月目", "12〜22か月目", "23か月目以降", "未登録"],
  "colorRange": ["#1e40af", "#60a5fa", "#bfdbfe", "#f59e0b", "#cbd5e1"],
  "colorLabel": null,
  "xLabel": "法人番号の指定日から数えた登録の時期の割合（%）",
  "yLabel": null,
  "xDomain": [0, 100],
  "height": 220
}
```

```spec title="法人種別ごとの社数と、登録した時期の割合（%）"
{ "input": "table", "from": "status_table" }
```

株式会社89,678社のうち、設立時に登録したのは40,131社（44.8%）です。設立後の登録は、1〜11か月目が5,188社（5.8%）、12〜22か月目が4,706社（5.2%）、23か月目以降が7,495社（8.4%）で、32,158社（35.9%）はまだ登録していません。設立時に登録しなかった49,547社のうち、1〜11か月目に登録したのは5,188社（10.5%）にとどまります。

合同会社36,287社では、設立時の登録が8,981社（24.7%）で、22,396社（61.7%）が未登録です。設立時に登録しなかった27,306社のうち、1〜11か月目に登録したのは1,612社（5.9%）です。

## 設立後に登録した会社の登録日は、設立から24か月目に集中する

設立時に登録しなかった会社について、登録までの月数ごとの会社数を、法人種別ごとの会社全体に対する割合で示します。図は26か月目までで、前の図の「23か月目以降」は27か月目以降を含みます。月数は、法人番号の指定日の月から登録日の月までの暦月の差です。

```sql id=late
-- プロットはしない。設立時に登録しなかった会社の数と、そのうち1〜11か月目に登録した会社の数・割合
SELECT kind_name, count(*) FILTER (WHERE d IS NULL OR d > 30) AS not_at_founding,
  count(*) FILTER (WHERE d > 30 AND m <= 11) AS m1_11,
  ROUND(count(*) FILTER (WHERE d > 30 AND m <= 11) * 100.0 / count(*) FILTER (WHERE d IS NULL OR d > 30), 1) AS pct
FROM cohort GROUP BY kind_name ORDER BY kind_name DESC
```

```sql id=hist
-- 設立後（指定日から31日以降）に登録した会社の、登録までの月数ごとの割合（%）。会社全体を100とする
SELECT c.kind_name, c.m, count(*) AS n,
  ROUND(count(*) * 100.0 / t.total, 2) AS pct
FROM cohort c
JOIN (SELECT kind_name, count(*) AS total FROM cohort GROUP BY 1) t USING (kind_name)
WHERE c.d > 30 AND c.m BETWEEN 1 AND 26
GROUP BY c.kind_name, c.m, t.total
ORDER BY c.kind_name DESC, c.m
```

```sql id=spike
-- プロットはしない。24か月目の登録数と、13〜22か月目の月平均、設立後に登録した会社に占める24か月目の割合
SELECT kind_name,
  max(n) FILTER (WHERE m = 24) AS m24,
  ROUND(avg(n) FILTER (WHERE m BETWEEN 13 AND 22), 0) AS avg13_22,
  ROUND(max(n) FILTER (WHERE m = 24) / avg(n) FILTER (WHERE m BETWEEN 13 AND 22), 1) AS ratio,
  max(n) FILTER (WHERE m = 23) AS m23,
  max(n) FILTER (WHERE m = 25) AS m25,
  max(n) FILTER (WHERE m = 12) AS m12,
  max(n) FILTER (WHERE m = 11) AS m11,
  max(n) FILTER (WHERE m = 13) AS m13,
  (SELECT count(*) FROM cohort c WHERE c.kind_name = h.kind_name AND c.d > 30) AS after_total,
  ROUND(max(n) FILTER (WHERE m = 24) * 100.0 / (SELECT count(*) FROM cohort c WHERE c.kind_name = h.kind_name AND c.d > 30), 1) AS share24
FROM hist h GROUP BY kind_name ORDER BY kind_name DESC
```

```sql id=by_month
-- プロットはしない。指定月ごとに、24か月目の登録数が23か月目と25か月目のどちらより多いかを判定し、多い指定月の数を数える
SELECT kind_name, count(*) AS months,
  count(*) FILTER (WHERE m24 > m23 AND m24 > m25) AS peak_months
FROM (
  SELECT kind_name, cm,
    count(*) FILTER (WHERE m = 23 AND d > 30) AS m23,
    count(*) FILTER (WHERE m = 24 AND d > 30) AS m24,
    count(*) FILTER (WHERE m = 25 AND d > 30) AS m25
  FROM cohort GROUP BY kind_name, cm
)
GROUP BY kind_name ORDER BY kind_name DESC
```

```spec title="設立後に登録した会社の、設立から登録までの月数別の割合"
{
  "plot": [
    {
      "mark": "line",
      "data": { "from": "hist" },
      "x": "m",
      "y": "pct",
      "stroke": "kind_name"
    },
    {
      "mark": "dot",
      "data": { "from": "hist" },
      "x": "m",
      "y": "pct",
      "fill": "kind_name",
      "tip": true
    },
    { "legend": "color" }
  ],
  "colorDomain": ["株式会社", "合同会社"],
  "colorRange": ["#3b82f6", "#22c55e"],
  "colorLabel": null,
  "xLabel": "法人番号の指定日の月から登録日の月までの月数",
  "xTickFormat": "d",
  "yLabel": "会社全体に対する割合（%）",
  "yGrid": true,
  "yZero": true,
  "height": 360
}
```

株式会社では、24か月目の登録が3,286社で、13〜22か月目の月平均399社の8.2倍です。前後の月は、23か月目が1,125社、25か月目が792社で、24か月目はどちらの月よりも多くなっています。12か月目も720社で、前後の11か月目（439社）と13か月目（483社）より多くなっています。合同会社も24か月目が894社で、13〜22か月目の月平均105社の8.5倍です。設立後に登録した会社のうち、24か月目に登録した割合は、株式会社が18.9%（17,389社中3,286社）、合同会社が18.2%（4,910社中894社）です。

この山は、特定の月の出来事ではありません。指定月が2023年11月から2024年9月までの11か月のうち、24か月目の登録数が23か月目と25か月目のどちらよりも多い指定月は、株式会社も合同会社も11か月すべてです。24か月目の登録が多いのは、登録した暦の月ではなく、設立からの経過期間に対応しています。24か月目の登録が多い理由は、このデータからは分かりません。

## 新しい取引先の登録番号は、取引を始めるときと設立から2年前後に確認する

この集計から、新設法人の取引先を管理する経理・購買の担当者が決められることは2つあります。

- 設立時に登録しなかった会社のうち、1〜11か月目に登録したのは株式会社で10.5%、合同会社で5.9%です。設立時に登録せず1〜11か月目にも登録しなかった44,359社のうち、32,158社（72.5%）は2026年11月末まで登録していません。取引先マスタには、登録番号の有無とあわせて、確認した日を持たせます
- 24か月目に登録した会社は、株式会社の全体の3.7%（89,678社中3,286社）です。件数は多くありませんが、法人番号の指定日から約2年たった取引先は、登録番号を再確認する対象にします

自社の取引先の法人番号の一覧があれば、次の SQL で登録状況と登録日を一括で引けます。`my_suppliers` は、取引先の法人番号（13桁）の列を持つ自社の表です。

```sql
SELECT s.legal_entity_number, i.registration_number, i.registration_date, i.is_registered
FROM my_suppliers s
LEFT JOIN invoice_issuers.invoices.issuers i USING (legal_entity_number)
```

登録が失効・取消になった法人は `is_registered` が `false` になるので、登録番号があっても現在の登録状況は `is_registered` で判定します。

## データの出典

本記事は国税庁「[適格請求書発行事業者公表サイト](https://www.invoice-kohyo.nta.go.jp/)」の全件データ（2026年11月30日作成分）と、国税庁「[法人番号公表サイト](https://www.houjin-bangou.nta.go.jp/)」の全件データを、2026年12月9日に集計しています。

Queriaは、国税庁の2つのデータの列名・単位・文字コードを揃え、メタデータを添えて公開しています。本記事で使った[適格請求書発行事業者のテーブル](/datasets/queria/invoice_issuers/invoices/issuers)と[法人番号のテーブル](/datasets/queria/houjin_bangou/legal_entities/legal_entity_numbers)から、取引先の法人番号を使って、登録の有無と登録日を自分で確認できます。
