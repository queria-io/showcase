---
format: 2
title: 練馬区で夜に使えるAEDは18台で、区民の94.3%はそれが1台も無い町丁目に住む
description: 練馬区が公開するAED設置箇所一覧395台のうち、夜に使えるのは18台です。区の202の町丁目のうち191にはその1台も無く、70万9,750人が住んでいます。
ogDescription: 練馬区が公開するAED設置箇所一覧395台のうち、夜に使えるのは18台でした。
publishedAt: 2026-09-26
updatedAt: 2026-12-29
author:
  name: UD
  url: https://udus.dev
tags:
  - AED
  - オープンデータ
  - 練馬区
datasets:
  - queria/nerima
  - queria/municipal_aed
sources:
  - title: AED設置箇所一覧
    url: https://www.city.nerima.tokyo.jp/kusei/tokei/opendata/opendatasite/hokenfukushi/aed.html
    publisher: 練馬区
  - title: 地域・年齢別人口
    url: https://www.city.nerima.tokyo.jp/kusei/tokei/opendata/opendatasite/tokei_kusei/population.html
    publisher: 練馬区
agentHint: municipal_aed.ods.aed で東京都の市区町村ごとに、開始時間と終了時間が 時:分 の形になっている台数と、そうでない台数を数えて比べて
socialAnnounce: |-
  練馬区が公開しているAED設置箇所一覧395台を数えました。

  夜に使えるのは18台。区の202の町丁目のうち191にはその1台も無く、そこに70万9,750人、区民の94.3%が住んでいます。
  Queriaは行政のオープンデータを整えて公開しています。
---

[練馬区のAED設置箇所一覧](https://www.city.nerima.tokyo.jp/kusei/tokei/opendata/opendatasite/hokenfukushi/aed.html)に載っている395台のうち、利用できる時刻と備考から夜に使えると判断できるのは18台でした。区の202の町丁目のうち191にはその18台が1台も無く、そこに区民の94.3%にあたる70万9,750人が住んでいます。395台のうち224台は20時より前に使えなくなります。

東京都内では21の市区町村が同じ様式でAEDの設置場所を公開していて、名称と住所のほかに、利用できる開始時刻と終了時刻の欄があります。学校は夜に閉まり、区民館には閉館時刻がありますが、心停止は開館時間の外でも起きます。この記事では時刻の欄を使って、夜に使えるAEDの台数と場所を集計します。

## 395台のうち224台は、20時より前に使えなくなる

開始時刻と終了時刻で分けると、内訳は次のとおりです。

```sql id=band
SELECT CASE WHEN "開始時間" IS NULL OR "終了時間" IS NULL OR NOT regexp_matches("開始時間", '^[0-9]{1,2}:[0-9]{2}$') OR NOT regexp_matches("終了時間", '^[0-9]{1,2}:[0-9]{2}$') THEN '時刻として読み取れない' WHEN "開始時間" = '00:00' AND "終了時間" = '24:00' THEN '0時から24時まで' WHEN "終了時間" = '22:00' THEN '22時まで' WHEN try_cast(split_part("終了時間", ':', 1) AS INT) BETWEEN 20 AND 21 THEN '20時台か21時台まで' ELSE '20時より前に終わる' END AS band, count(*) AS n FROM nerima.ods.aed GROUP BY 1 ORDER BY n DESC
```

```sql id=table_1
SELECT band AS '使える時間帯', n AS '台数' FROM band ORDER BY 2 DESC
```

```spec
{
  "input": "table",
  "from": "table_1"
}
```

最も多いのは20時より前に終わるもので224台、全体の半分を超えます。20時台か21時台までのものが146台で、ここまでで370台、全体の93.7%です。

22時まで使えるものが10台、開始が0時・終了が24時と記録されているものが13台でした。この13台が、一覧の上で24時間使えるものです。

残る2台は、開始も終了も `-` と書かれているものが1台と、`0.395833333` のような小数が入っているものが1台です。小数は、表計算ソフトが内部で持つ時刻の形のまま書き出された値です。この2台は何時まで使えるかを読み取れないので、時間帯の集計からは除いています（終了時刻の `0.75` を整数の時として読むと1時になり、「20時より前に終わる」に入ってしまうためです）。台数だけを集計する以降の表には、395台の一部として含めています。

```spec
{
  "plot": [
    {
      "mark": "barX",
      "data": {
        "from": "band"
      },
      "x": "n",
      "y": "band",
      "sort": {
        "y": "data"
      },
      "fill": "#3b82f6",
      "tip": true
    },
    {
      "mark": "text",
      "data": {
        "from": "band"
      },
      "x": "n",
      "y": "band",
      "sort": {
        "y": "data"
      },
      "text": "n",
      "dx": 4,
      "textAnchor": "start"
    }
  ],
  "xLabel": "台数",
  "xGrid": true,
  "xZero": true,
  "yLabel": "",
  "yReverse": true,
  "height": 200
}
```

## 夜に使える18台は、保健相談所・区役所・駐車場・休日の診療所などにある

同じ一覧には、利用可能時間の特記事項を書く欄（備考）があります。備考の内容を集計すると次のとおりです。

```sql id=notes
SELECT count(*) AS total, count(*) FILTER (WHERE "利用可能日時特記事項" IS NOT NULL AND "利用可能日時特記事項" <> '') AS with_notes, count(*) FILTER (WHERE "利用可能日時特記事項" LIKE '%常時利用可能%') AS always, count(*) FILTER (WHERE "利用可能日時特記事項" LIKE '%時間外%') AS after_hours, count(*) FILTER (WHERE "利用可能日時特記事項" LIKE '%声掛け%') AS call_guard, count(*) FILTER (WHERE "利用可能日時特記事項" LIKE '%休館%' OR "利用可能日時特記事項" LIKE '%閉館%' OR "利用可能日時特記事項" LIKE '%改修%') AS closed_days FROM nerima.ods.aed
```

```sql id=table_2
SELECT total AS '台数', with_notes AS '備考の記載あり', always AS 'うち常時利用可能', after_hours AS 'うち時間外', call_guard AS 'うち声掛け', closed_days AS 'うち休館日・改修の記載' FROM notes
```

```spec
{
  "input": "table",
  "from": "table_2"
}
```

395台のうち327台に備考があり、その中に時間外の扱いを書いたものがあります。

```sql id=by_column
SELECT CASE WHEN "開始時間" = '00:00' AND "終了時間" = '24:00' THEN '時刻の欄が0時〜24時' ELSE '時刻の欄はそれ以外' END AS band, CASE WHEN "利用可能日時特記事項" LIKE '%時間外%' OR "利用可能日時特記事項" LIKE '%常時利用可能%' OR "利用可能日時特記事項" LIKE '%声掛け%' THEN '備考に時間外の記載あり' ELSE '備考に記載なし' END AS note, count(*) AS n FROM nerima.ods.aed GROUP BY 1, 2 ORDER BY 1, 3 DESC
```

```sql id=table_3
SELECT band AS '時刻の欄', note AS '備考欄', n AS '台数' FROM by_column ORDER BY 1, 3 DESC
```

```spec
{
  "input": "table",
  "from": "table_3"
}
```

時刻の欄では夜まで使えないのに、備考に時間外の記載があるものが5台あります。区役所の本庁舎3か所と西庁舎、石神井庁舎で、いずれも「完全閉庁日と年末年始を除く※時間外でも、西庁舎1階夜間入口から、警備員に声掛けすると利用可能」（石神井庁舎は地下1階の警備室）と書かれています。

5台の終了時刻は 17:15 が2つ、19:00、21:30、22:00 です。22:00の1台（本庁舎アトリウム）は、前の表で「22時まで」に入れた10台のうちの1台でもあります。

時刻の欄が0時〜24時の13台のうち12台にも備考があります。9台は「屋外設置であるため、常時利用可能（機器整備中は除く）」で、3つの診療所は「平日23時〜8:30／土日祝22時〜8:30は警備員に声掛けすることで使用可能」と、深夜は警備員への声掛けが必要です。

この記事の「夜に使える18台」は、時刻の欄が `0:00`〜`24:00` の13台に、備考に「時間外」「常時利用可能」「声掛け」のいずれかを含む5台を加えた数です。「夜間利用がある場合、最大21:30まで」のように使える時間の上限を書いた備考は、時間外に使えるという意味ではないので含めていません。18台のうち、区役所の5台と診療所の3台は警備員への声掛けが前提で、実際にその時刻に建物へ入れるかどうかはデータからは確認できません。

## 夜に使える18台の場所

一覧には緯度・経度の欄がありますが、空欄です。住所の欄は「東京都練馬区旭丘2-21-1」のように町名と丁目の番号を含むので、この記事では住所の文字列から町丁目を読み取ります。

住所が練馬区の外にあるのは、区の宿泊施設の4台です。岩井少年自然の家、武石少年自然の家の本館と新館、軽井沢少年自然の家で、時刻の欄は 8:30〜17:30 です。この4台の備考には「宿泊者がいる場合は24時間利用可能」と書かれていますが、「時間外」「常時利用可能」「声掛け」のどれにも当たらないので、18台には入っていません。

```sql id=night_list
SELECT "名称" AS '名称', "設置位置" AS '設置位置', CASE WHEN "開始時間" = '00:00' AND "終了時間" = '24:00' THEN '時刻の欄' ELSE '備考欄' END AS '夜に使えると分かる欄' FROM nerima.ods.aed WHERE (("開始時間" = '00:00' AND "終了時間" = '24:00') OR "利用可能日時特記事項" LIKE '%時間外%' OR "利用可能日時特記事項" LIKE '%常時利用可能%' OR "利用可能日時特記事項" LIKE '%声掛け%') ORDER BY 3, 1
```

```sql id=table_5
SELECT * FROM night_list ORDER BY 3, 1
```

```spec
{
  "input": "table",
  "from": "table_5"
}
```

名称で分けると、保健相談所が5か所、休日の診療所が3か所、区立の駐車場と自転車駐車場が4か所、区役所の庁舎が5か所です。残る1つは「しらゆり荘」で、この一覧には施設の種別の欄がないので、どのような施設かは分かりません。

設置位置の欄も集計しました。

```sql id=outdoor
SELECT CASE WHEN (("開始時間" = '00:00' AND "終了時間" = '24:00') OR "利用可能日時特記事項" LIKE '%時間外%' OR "利用可能日時特記事項" LIKE '%常時利用可能%' OR "利用可能日時特記事項" LIKE '%声掛け%') THEN '夜に使える18台' ELSE 'それ以外の377台' END AS '区分', CASE WHEN "設置位置" LIKE '%屋外%' THEN '敷地内の屋外' WHEN "設置位置" IS NULL OR "設置位置" = '' THEN '記載なし' ELSE '屋外の記載なし' END AS '設置位置の欄', count(*) AS '台数' FROM nerima.ods.aed GROUP BY 1, 2 ORDER BY 1, 3 DESC
```

```sql id=table_6
SELECT * FROM outdoor ORDER BY 1, 3 DESC
```

```spec
{
  "input": "table",
  "from": "table_6"
}
```

設置位置に「屋外」と書かれているのは5台だけで、5台とも夜に使える18台に含まれます。それ以外の377台には、屋外の記載がありません。

設置位置と備考が一致しない台もあります。区立駐車場の4台は、設置位置が「地下1階駐車場管理室内」などの屋内ですが、備考は「屋外設置であるため、常時利用可能」です。どちらが正しいかは、この一覧からは判断できません。

## 夜に使えるAEDが無い191の町丁目に、区民の94.3%が住んでいる

練馬区は[町丁目ごとの人口も毎月公開しています](https://www.city.nerima.tokyo.jp/kusei/tokei/opendata/opendatasite/tokei_kusei/population.html)。18台の住所から町丁目を読み取り、町丁目ごとに集計しました。丁目のない町は町の全体を1地区と数え、区全体で202地区です。

```sql id=coverage
WITH t AS (SELECT area_level, town, town_name, chome_number, total FROM nerima.population.by_town WHERE survey_month = DATE '2026-06-01'), p AS (SELECT translate(town, '０１２３４５６７８９', '0123456789') AS area, total AS pop, '東京都練馬区' || town_name || coalesce(chome_number || '-', '') AS prefix FROM t WHERE area_level = '丁目' OR (area_level = '町域計' AND town_name NOT IN (SELECT town_name FROM t WHERE area_level = '丁目'))), aed AS (SELECT "所在地_連結表記" AS address FROM nerima.ods.aed WHERE ("開始時間" = '00:00' AND "終了時間" = '24:00') OR "利用可能日時特記事項" LIKE '%時間外%' OR "利用可能日時特記事項" LIKE '%常時利用可能%' OR "利用可能日時特記事項" LIKE '%声掛け%'), j AS (SELECT p.area, p.pop, count(aed.address) AS n FROM p LEFT JOIN aed ON starts_with(aed.address, p.prefix) GROUP BY p.area, p.pop) SELECT CASE WHEN n = 0 THEN '夜に使えるAEDが無い' ELSE '夜に使えるAEDがある' END AS coverage, count(*) AS areas, sum(pop) AS pop FROM j GROUP BY 1 ORDER BY pop DESC
```

```sql id=table_7
SELECT coverage AS '町丁目', areas AS '地区数', pop AS '人口' FROM coverage ORDER BY 3 DESC
```

```spec
{
  "input": "table",
  "from": "table_7"
}
```

202の町丁目のうち、夜に使えるAEDがあるのは11でした。残る191の町丁目には1台もなく、そこに住んでいるのは70万9,750人、区民の94.3%です。

この数字は、AEDが町丁目の区画の中にあるかどうかだけで判定していて、隣の町丁目にある1台は「無い」側に含めています。時刻の欄だけで判断した13台で集計しても、AEDが無い町丁目は同じ191です。備考から加えた5台は、すべて13台がある11の町丁目の中にあります。

人口の多い町丁目から並べると、次のとおりです。

```spec
{
  "plot": [
    {
      "mark": "barX",
      "data": {
        "from": "top"
      },
      "x": "pop",
      "y": "area",
      "sort": {
        "y": "data"
      },
      "fill": "#3b82f6",
      "tip": true
    },
    {
      "mark": "text",
      "data": {
        "from": "top"
      },
      "x": "pop",
      "y": "area",
      "sort": {
        "y": "data"
      },
      "text": "pop",
      "dx": 4,
      "textAnchor": "start"
    }
  ],
  "xLabel": "人口（2026年6月1日）",
  "xGrid": true,
  "xZero": true,
  "yLabel": "",
  "height": 300
}
```

最も人口が多いのは光が丘3丁目の8,685人で、関町南4丁目、田柄4丁目と続きます。町丁目は広さがそれぞれ違うので、この順位はAEDから最も遠い地域の順位ではありません。人口が7千人を超える町丁目が4つあり、そのどれにも夜に使えるAEDは1台もありません。

## まとめ

- 練馬区のAED設置箇所一覧395台のうち、夜に使えるのは18台です。内訳は保健相談所5、休日の診療所3、区立の駐車場と自転車駐車場4、区役所の庁舎5、しらゆり荘1です
- 18台が1台も無い町丁目は202のうち191で、そこに70万9,750人、区民の94.3%が住んでいます
- 395台のうち224台は20時より前に、146台は20時台か21時台までに使えなくなります
- 設置位置に屋外と書かれているのは5台で、5台とも夜に使える18台に含まれます
- 18台のうち、区役所の5台と診療所の3台は、警備員への声掛けが前提です

## データの出典

本記事は、練馬区の[AED設置箇所一覧](/datasets/queria/nerima/ods/aed)と[地域・年齢別人口](/datasets/queria/nerima/population/by_town)を、2026年9月26日時点で公開されていた内容で集計しています。人口は2026年6月1日現在のものです。

Queriaは、自治体が公開したCSVを、自治体標準オープンデータセットの定義書の列名にそろえて公開しています。[全国のAEDのテーブル](/datasets/queria/municipal_aed/ods/aed)には東京都内の21の市区町村のデータが入っているので、担当している市区町村に置き換えて時刻の欄を集計できます。時刻の書き方は自治体ごとに違うので、13台という数は他の自治体の数字とそのままは比較できません。

```sql id=orgs
SELECT count(DISTINCT "全国地方公共団体コード") AS municipalities, count(*) AS rows FROM municipal_aed.ods.aed WHERE "全国地方公共団体コード" LIKE '13%'
```

```sql id=areas
SELECT count(*) AS areas FROM nerima.population.by_town WHERE survey_month = DATE '2026-06-01' AND area_level = '丁目'
```

```sql id=top
WITH t AS (SELECT area_level, town, town_name, chome_number, total FROM nerima.population.by_town WHERE survey_month = DATE '2026-06-01'), p AS (SELECT translate(town, '０１２３４５６７８９', '0123456789') AS area, total AS pop, '東京都練馬区' || town_name || coalesce(chome_number || '-', '') AS prefix FROM t WHERE area_level = '丁目' OR (area_level = '町域計' AND town_name NOT IN (SELECT town_name FROM t WHERE area_level = '丁目'))), aed AS (SELECT "所在地_連結表記" AS address FROM nerima.ods.aed WHERE ("開始時間" = '00:00' AND "終了時間" = '24:00') OR "利用可能日時特記事項" LIKE '%時間外%' OR "利用可能日時特記事項" LIKE '%常時利用可能%' OR "利用可能日時特記事項" LIKE '%声掛け%'), j AS (SELECT p.area, p.pop, count(aed.address) AS n FROM p LEFT JOIN aed ON starts_with(aed.address, p.prefix) GROUP BY p.area, p.pop) SELECT area, pop FROM j WHERE n = 0 ORDER BY pop DESC LIMIT 10
```

```sql id=night13
WITH t AS (SELECT area_level, town, town_name, chome_number, total FROM nerima.population.by_town WHERE survey_month = DATE '2026-06-01'), p AS (SELECT translate(town, '０１２３４５６７８９', '0123456789') AS area, total AS pop, '東京都練馬区' || town_name || coalesce(chome_number || '-', '') AS prefix FROM t WHERE area_level = '丁目' OR (area_level = '町域計' AND town_name NOT IN (SELECT town_name FROM t WHERE area_level = '丁目'))), aed AS (SELECT "所在地_連結表記" AS address FROM nerima.ods.aed WHERE "開始時間" = '00:00' AND "終了時間" = '24:00'), j AS (SELECT p.area, p.pop, count(aed.address) AS n FROM p LEFT JOIN aed ON starts_with(aed.address, p.prefix) GROUP BY p.area, p.pop) SELECT CASE WHEN n = 0 THEN '夜に使えるAEDが無い' ELSE '夜に使えるAEDがある' END AS coverage, count(*) AS areas, sum(pop) AS pop FROM j GROUP BY 1 ORDER BY pop DESC
```

```sql id=hall_end
SELECT "名称", "開始時間", "終了時間" FROM nerima.ods.aed WHERE NOT ("開始時間" = '00:00' AND "終了時間" = '24:00') AND (("開始時間" = '00:00' AND "終了時間" = '24:00') OR "利用可能日時特記事項" LIKE '%時間外%' OR "利用可能日時特記事項" LIKE '%常時利用可能%' OR "利用可能日時特記事項" LIKE '%声掛け%') ORDER BY "終了時間", "名称"
```

```sql id=provisos
SELECT count(*) AS night, count(*) FILTER (WHERE "利用可能日時特記事項" LIKE '%機器整備中%') AS maintenance, count(*) FILTER (WHERE "利用可能日時特記事項" LIKE '%完全閉庁日%') AS office_closed, count(*) FILTER (WHERE "利用可能日時特記事項" LIKE '%年末年始%') AS new_year, count(*) FILTER (WHERE "利用可能日時特記事項" IS NULL OR "利用可能日時特記事項" = '') AS no_notes, count(*) FILTER (WHERE "利用可能日時特記事項" LIKE '%休館%' OR "利用可能日時特記事項" LIKE '%閉館%' OR "利用可能日時特記事項" LIKE '%改修%') AS closed_days FROM nerima.ods.aed WHERE (("開始時間" = '00:00' AND "終了時間" = '24:00') OR "利用可能日時特記事項" LIKE '%時間外%' OR "利用可能日時特記事項" LIKE '%常時利用可能%' OR "利用可能日時特記事項" LIKE '%声掛け%')
```
