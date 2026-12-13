---
format: 2
title: 建設業者への行政処分は、許可1万社あたり高知県が231件、愛知県が9件で、25倍の差があります
description: 2022〜2025年の4年間に都道府県が出した建設業者への行政処分を、知事許可の業者数で割って比較しました。高知県は1万社あたり231件、愛知県は9件でした。
publishedAt: 2026-12-01
author:
  name: UD
  url: https://udus.dev
tags:
  - 建設業
  - 行政処分
  - コンプライアンス
datasets:
  - queria/mlit as mlit
  - queria/etsuran as etsuran
  - queria/address_br as address_br
sources:
  - title: ネガティブ情報等検索サイト
    url: https://www.mlit.go.jp/nega-inf/
    publisher: 国土交通省
  - title: 建設業者・宅建業者等企業情報検索システム
    url: https://etsuran2.mlit.go.jp/TAKKEN/
    publisher: 国土交通省
agentHint: 営業停止になった建設業者の停止日数を、違反の内容別に出して。許可のない工事の請負と技術者の配置で停止日数がどれだけ違うかも見たい
socialAnnounce: |
  建設業者への行政処分を、知事許可の業者数で割って都道府県別に比較しました。

  1万社あたりの件数は、高知県が231件、愛知県が9件です。複数の県に営業所を持つ建設会社の、拠点ごとの社内監査に。
  Queriaは行政のオープンデータを業務で使える形に整えて公開しています
---

2022〜2025年の4年間に、都道府県が建設業者に出した行政処分は1,423件でした。知事の許可を受けた業者1万社あたりに直すと、47都道府県の合計で34.9件です。都道府県別では、高知県が230.5件で最も多く、愛知県は9.3件で、25倍の差があります。

処分の理由と種類も県によって違います。高知県の処分53件のうち32件は、違反の説明に「技術者」が出てきます。大阪府は処分325件のうち108件が許可の取消で、許可を得ずに請け負ったと説明される処分が78件あります。複数の県に営業所を持つ建設会社の法務・コンプライアンス担当者は、拠点のある県ごとに処分の種類と違反の内容が違うことを前提に、社内監査の項目を決められます。

使ったデータは、国土交通省の「ネガティブ情報等検索サイト」にある建設業者への行政処分（`mlit.disposition.administrative_actions`）と、「建設業者・宅建業者等企業情報検索システム」の許可業者の一覧（`etsuran.construction.contractor`）です。行政処分は、処分した行政庁・処分の日付・処分の種類（指示・営業停止・許可取消）・違反の内容の説明を持ちます。許可業者の一覧は、許可した行政庁と許可の種類（知事・大臣）を持ちます。

処分の件数は、処分した都道府県と同じ都道府県の知事許可の業者数で割りました。国土交通大臣が許可した業者への処分は、地方整備局などが出すので含めていません。処分した都道府県の分を数えているため、許可番号が大臣許可の処分が4件、許可番号の種類が読み取れない処分が79件含まれます。分母の業者数は、2026年11月に収録した一覧の件数なので、2022〜2025年に許可を取り消された業者は入っていません。処分の件数が多いのが、違反が多いからか、取り締まりが厳しいからか、公表の基準が県で違うからかは、このデータからは分かりません。

## 1万社あたりの処分は、高知県が最も多く、上位5県で全体の37%を占める

下の地図は、2022〜2025年の処分件数を、知事許可の業者1万社あたりに直して塗ったものです。濃いほど多い県です。

```sql id=rate
-- 都道府県別の処分件数と、知事許可の業者1万社あたりの件数（2022〜2025年）
WITH lic AS (
  SELECT authority, COUNT(*) AS licensed
  FROM etsuran.construction.contractor
  WHERE license_kind = '知事'
  GROUP BY authority
), act AS (
  SELECT authority, COUNT(*) AS n,
    SUM((action_type = '許可取消')::INT) AS torikeshi,
    SUM((action_type = '営業停止')::INT) AS teishi,
    SUM((action_type = '指示')::INT) AS shiji
  FROM mlit.disposition.administrative_actions
  WHERE field = '建設業者' AND action_type IS NOT NULL
    AND action_date BETWEEN DATE '2022-01-01' AND DATE '2025-12-31'
  GROUP BY authority
)
SELECT p.prefecture_code, l.authority AS prefecture, l.licensed, COALESCE(a.n, 0) AS n,
  COALESCE(a.torikeshi, 0) AS torikeshi, COALESCE(a.teishi, 0) AS teishi, COALESCE(a.shiji, 0) AS shiji,
  ROUND(COALESCE(a.n, 0) * 10000.0 / l.licensed, 1) AS per10k
FROM lic l
JOIN address_br.addresses.prefectures p ON p.prefecture = l.authority
LEFT JOIN act a ON a.authority = l.authority
ORDER BY per10k DESC, prefecture
```

```spec title="知事許可の業者1万社あたりの処分件数（2022〜2025年）"
{
  "map": [
    {
      "mark": "area",
      "data": { "from": "rate" },
      "area": "prefecture",
      "code": "prefecture_code",
      "fill": "per10k",
      "label": "prefecture",
      "name": "1万社あたりの処分件数"
    }
  ],
  "longitude": 137.5,
  "latitude": 38.3,
  "zoom": 4
}
```

件数が最も多い高知県は2,299社に53件で、230.5件です。次いで宮城県の98.9件、大阪府の97.8件、奈良県の83.6件、福島県の66.5件が続きます。この5県の許可業者は47都道府県の13.1%ですが、処分は527件で全体の37%を占めます。1万社あたり50件を超える県は9県あります。

最も少ないのは鳥取県の5.5件で、次が愛知県の9.3件、広島県の9.5件です。鳥取県は許可業者が1,814社で、処分は4年間で1件です。件数が少ない県は1件の増減で値が変わります。許可業者が2万社を超える県のうち、最も少ないのは愛知県の9.3件です。

```sql id=rank
-- 上位10県と、許可業者が多い県のうち下位5県（地図と同じ値）
WITH r AS (SELECT *, ROW_NUMBER() OVER (ORDER BY per10k DESC, prefecture) AS rn FROM rate)
SELECT prefecture, per10k,
  CASE WHEN rn <= 10 THEN '上位10県' ELSE '許可業者が1万社以上の県のうち下位5県' END AS grp
FROM r
WHERE rn <= 10 OR prefecture IN (SELECT prefecture FROM rate WHERE licensed >= 10000 ORDER BY per10k, prefecture LIMIT 5)
ORDER BY per10k DESC, prefecture
```

```spec title="上位10県と、許可業者が1万社以上ある県の下位5県"
{
  "plot": [
    {
      "mark": "barX",
      "data": { "from": "rank" },
      "x": "per10k",
      "y": "prefecture",
      "sort": { "y": "data" },
      "fill": "grp",
      "tip": true
    },
    { "legend": "color" }
  ],
  "colorDomain": ["上位10県", "許可業者が1万社以上の県のうち下位5県"],
  "colorRange": ["#3b82f6", "#94a3b8"],
  "colorLabel": null,
  "xLabel": "1万社あたりの処分件数",
  "xGrid": true,
  "yLabel": null,
  "marginLeft": 70,
  "height": 460
}
```

```sql id=nation
-- 47都道府県の合計と、上位5県の割合（プロットはしない）
SELECT SUM(licensed) AS licensed, SUM(n) AS n,
  ROUND(SUM(n) * 10000.0 / SUM(licensed), 1) AS per10k,
  SUM(n) FILTER (WHERE prefecture IN ('高知県', '宮城県', '大阪府', '奈良県', '福島県')) AS top5_n,
  ROUND(SUM(n) FILTER (WHERE prefecture IN ('高知県', '宮城県', '大阪府', '奈良県', '福島県')) * 100.0 / SUM(n), 1) AS top5_n_pct,
  ROUND(SUM(licensed) FILTER (WHERE prefecture IN ('高知県', '宮城県', '大阪府', '奈良県', '福島県')) * 100.0 / SUM(licensed), 1) AS top5_licensed_pct,
  COUNT(*) FILTER (WHERE per10k >= 50) AS over50
FROM rate
```

## 高知県は指示が多く、大阪府は許可の取消が多い

処分の種類は3つあります。指示は是正を命じるもの、営業停止は一定期間の営業を止めるもの、許可取消は建設業を続けられなくなるものです。下の図は、5県とそれ以外の42都道府県について、種類ごとの処分件数を許可業者1万社あたりに直したものです。

```sql id=types
-- 種類別の処分件数（1万社あたり）。上位5県とその他42都道府県
WITH lic AS (
  SELECT CASE WHEN authority IN ('高知県', '宮城県', '大阪府', '奈良県', '福島県') THEN authority ELSE 'その他42都道府県' END AS grp,
    COUNT(*) AS licensed
  FROM etsuran.construction.contractor
  WHERE license_kind = '知事' AND authority IN (SELECT prefecture FROM address_br.addresses.prefectures)
  GROUP BY 1
), act AS (
  SELECT CASE WHEN authority IN ('高知県', '宮城県', '大阪府', '奈良県', '福島県') THEN authority ELSE 'その他42都道府県' END AS grp,
    action_type, COUNT(*) AS n
  FROM mlit.disposition.administrative_actions
  WHERE field = '建設業者' AND action_type IS NOT NULL
    AND action_date BETWEEN DATE '2022-01-01' AND DATE '2025-12-31'
    AND authority IN (SELECT prefecture FROM address_br.addresses.prefectures)
  GROUP BY 1, 2
)
SELECT l.grp, a.action_type, a.n, l.licensed, ROUND(a.n * 10000.0 / l.licensed, 1) AS per10k
FROM lic l JOIN act a USING (grp)
ORDER BY l.grp, a.action_type
```

```spec title="処分の種類別の件数（知事許可の業者1万社あたり、2022〜2025年）"
{
  "plot": [
    {
      "mark": "barX",
      "data": { "from": "types" },
      "x": "per10k",
      "y": "grp",
      "fill": "action_type",
      "sort": { "y": "-x" },
      "tip": true
    },
    { "legend": "color" }
  ],
  "colorDomain": ["指示", "営業停止", "許可取消"],
  "colorRange": ["#93c5fd", "#3b82f6", "#b91c1c"],
  "colorLabel": null,
  "xLabel": "1万社あたりの処分件数",
  "xGrid": true,
  "yLabel": null,
  "marginLeft": 110,
  "height": 300
}
```

高知県は指示が139.2件で、その他42都道府県の12.6件の11倍です。営業停止も87.0件で、その他の7.6件の11倍あります。許可取消は1件（1万社あたり4.3件）です。

大阪府は許可取消が32.5件で、その他の5.1件の6.4倍です。営業停止も43.6件あります。奈良県は営業停止が18件（1万社あたり60.2件）、宮城県は指示が43件（同57.4件）です。

## 高知県は主任技術者の配置、大阪府は許可のない工事の請負が目立つ

違反の説明に特定の言葉が出てくる処分の件数を集計します。「技術者」は説明に「技術者」を含む処分、「許可のない工事の請負」は「許可を得ず」などを含む処分、「所在不明」は「所在」と「確知」を含む処分、「労働災害」は「労働者」か「死亡」を含む処分です。1件の処分が複数に当てはまることがあります。

```sql id=reasons
-- 違反の説明にある言葉で数えた処分件数（2022〜2025年）。1件が複数に当てはまることがある
WITH a AS (
  SELECT authority,
    (violation_summary LIKE '%技術者%')::INT AS gijutsu,
    (violation_summary LIKE '%許可を得ず%' OR violation_summary LIKE '%許可を受けず%'
      OR violation_summary LIKE '%許可を有せず%' OR violation_summary LIKE '%許可を受けない%')::INT AS mukyoka,
    (violation_summary LIKE '%所在%確知%')::INT AS shozai,
    (violation_summary LIKE '%労働者%' OR violation_summary LIKE '%死亡%')::INT AS rosai
  FROM mlit.disposition.administrative_actions
  WHERE field = '建設業者' AND action_type IS NOT NULL
    AND action_date BETWEEN DATE '2022-01-01' AND DATE '2025-12-31'
    AND authority IN (SELECT prefecture FROM address_br.addresses.prefectures)
)
SELECT CASE WHEN authority IN ('高知県', '宮城県', '大阪府', '奈良県', '福島県') THEN authority ELSE 'その他42都道府県' END AS "県",
  COUNT(*) AS "処分の件数",
  SUM(gijutsu) AS "技術者",
  SUM(mukyoka) AS "許可のない工事の請負",
  SUM(shozai) AS "所在不明",
  SUM(rosai) AS "労働災害"
FROM a
GROUP BY 1
ORDER BY COUNT(*) DESC
```

```spec
{
  "input": "table",
  "from": "reasons"
}
```

高知県は53件のうち32件が「技術者」です。32件のうち31件の説明に主任技術者が、4件に監理技術者が出てきます（両方を含むものがあります）。30件は、説明に「営業所」と「技術者」の両方が出てきます。営業所に置いている技術者を、主任技術者として配置した事例が含まれます。その他42都道府県では、896件のうち112件（12.5%）です。

大阪府は325件のうち79件（24.3%）が「技術者」、78件（24.0%）が「許可のない工事の請負」です。その他42都道府県で許可のない工事の請負は51件（5.7%）なので、大阪府の比率は4倍以上です。宮城県は74件のうち9件が「所在不明」で、役員の所在が分からない会社の許可を取り消した処分です。

```sql id=kochi_pattern
-- 高知県の「技術者」の処分の内訳（プロットはしない）
SELECT COUNT(*) AS n,
  SUM((violation_summary LIKE '%主任技術者%')::INT) AS shunin,
  SUM((violation_summary LIKE '%監理技術者%')::INT) AS kanri,
  SUM((violation_summary LIKE '%営業所%技術者%')::INT) AS eigyosho
FROM mlit.disposition.administrative_actions
WHERE field = '建設業者' AND action_type IS NOT NULL AND authority = '高知県'
  AND violation_summary LIKE '%技術者%'
  AND action_date BETWEEN DATE '2022-01-01' AND DATE '2025-12-31'
```

## 高知県の処分は、4年間とも1万社あたり39件以上ある

処分が多い3県が、特定の年に集中しているかを年別に見ます。下の図は、高知県・宮城県・大阪府と、残りの44都道府県の1万社あたりの処分件数を、年ごとに並べたものです。

```sql id=trend
-- 年別の処分件数（1万社あたり）。高知県・宮城県・大阪府と他の44都道府県
WITH lic AS (
  SELECT authority, COUNT(*) AS licensed
  FROM etsuran.construction.contractor
  WHERE license_kind = '知事' AND authority IN (SELECT prefecture FROM address_br.addresses.prefectures)
  GROUP BY authority
), a AS (
  SELECT authority, YEAR(action_date) AS y, COUNT(*) AS n
  FROM mlit.disposition.administrative_actions
  WHERE field = '建設業者' AND action_type IS NOT NULL
    AND action_date BETWEEN DATE '2022-01-01' AND DATE '2025-12-31'
  GROUP BY 1, 2
), g AS (
  SELECT CASE WHEN l.authority IN ('高知県', '宮城県', '大阪府') THEN l.authority ELSE 'その他44都道府県' END AS grp,
    l.licensed, yy.y, COALESCE(a.n, 0) AS n
  FROM lic l
  CROSS JOIN (SELECT UNNEST([2022, 2023, 2024, 2025]) AS y) yy
  LEFT JOIN a ON a.authority = l.authority AND a.y = yy.y
)
SELECT grp, y, SUM(n) AS n, SUM(licensed) AS licensed, ROUND(SUM(n) * 10000.0 / SUM(licensed), 1) AS per10k
FROM g
GROUP BY grp, y
ORDER BY grp, y
```

```spec title="年別の処分件数（知事許可の業者1万社あたり）"
{
  "plot": [
    {
      "mark": "line",
      "data": { "from": "trend" },
      "x": "y",
      "y": "per10k",
      "stroke": "grp",
      "strokeWidth": 2,
      "tip": true
    },
    {
      "mark": "dot",
      "data": { "from": "trend" },
      "x": "y",
      "y": "per10k",
      "fill": "grp",
      "tip": true
    },
    { "legend": "color" }
  ],
  "colorDomain": ["高知県", "宮城県", "大阪府", "その他44都道府県"],
  "colorRange": ["#b91c1c", "#f59e0b", "#3b82f6", "#94a3b8"],
  "colorLabel": null,
  "xLabel": "処分の年",
  "xTickFormat": "d",
  "yLabel": "1万社あたりの処分件数",
  "yGrid": true,
  "height": 320
}
```

高知県は2022年が43.5件、2023年が60.9件、2024年が87.0件、2025年が39.1件で、4年とも他の44都道府県の6.0〜7.9件を大きく上回ります。大阪府は2023年の12.0件から2024年の34.0件に増えるなど、年による変動が大きい県です。宮城県は2024年が45.4件で最も多く、2025年は9.4件でした。

## 拠点のある県の処分の種類と違反の内容を、社内監査の優先順位に使う

複数の県に営業所を持つ建設会社は、拠点のある県で過去4年にどの種類の処分が出ているかを確認し、社内監査の項目に反映できます。高知県の拠点なら営業所の技術者を主任技術者として配置していないか、大阪府の拠点なら許可を持たない工事を請け負っていないかを、監査の項目にできます

## データの出典

本記事は、国土交通省の[ネガティブ情報等検索サイト](https://www.mlit.go.jp/nega-inf/)にある建設業者への行政処分（2022年1月〜2025年12月の処分日）と、[建設業者・宅建業者等企業情報検索システム](https://etsuran2.mlit.go.jp/TAKKEN/)の許可業者の一覧（2026年11月に収録）を集計しています。

記事で使ったテーブルは、処分を受けた業者の名前・所在地・法人番号・違反の説明まで持っています。建設業の行政処分は[行政処分のテーブル](/datasets/queria/mlit/disposition/administrative_actions)に、許可業者は[許可業者のテーブル](/datasets/queria/etsuran/construction/contractor)にあります。Queriaは、列名・単位・文字コードを揃え、テーブルや列の意味をメタデータとして添えて公開しています。データを集めて整える手間をかけずに、自社の拠点がある県の処分の種類と違反の内容を確かめ、社内監査の項目を決める判断に時間を使えます。
