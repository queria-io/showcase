---
format: 2
title: 消費者物価の7割超の品目が値上がりする状態は54か月続き、消費税の引き上げのあとの12か月より長い
description: 消費者物価指数で値段を調べている品目のうち、前年同月より値上がりした品目の割合は2022年6月から2026年11月まで54か月続けて7割を超えました。消費税の引き上げのあと7割を超えていた期間は、1997年・2014年・2019年のどれも12か月です。
publishedAt: 2026-06-24
updatedAt: 2026-12-26
author:
  name: UD
  url: https://udus.dev
tags:
  - 物価
  - 消費者物価指数
  - インフレ
datasets:
  - queria/e_stat
sources:
  - title: 消費者物価指数（CPI）
    url: https://www.stat.go.jp/data/cpi/
    publisher: 総務省統計局
  - title: 2020年基準 消費者物価指数の解説
    url: https://www.stat.go.jp/data/cpi/2020/kaisetsu/pdf/1.pdf
    publisher: 総務省統計局
  - title: 消費者物価指数 2025年基準改定に伴う公表スケジュール
    url: https://www.stat.go.jp/data/cpi/2025/pdf/2025_sche.pdf
    publisher: 総務省統計局
  - title: 消費者物価指数 2025年基準改定について
    url: https://www.stat.go.jp/data/cpi/2025/sokyu.html
    publisher: 総務省統計局
agentHint: 2026年11月に前年同月より10%以上値上がりした品目を、上昇率の大きい順に品目名と指数で出して
socialAnnounce: |-
  消費者物価指数の品目のうち前年同月より値上がりした品目の割合は、2022年6月から54か月続けて7割超。1997年・2014年・2019年の消費税の引き上げのあとは12か月で7割を割りました。

  販売価格の改定の判断に。Queriaは行政のオープンデータを業務で使える形に整えて公開しています。
---

2026年11月は、消費者物価指数の571品目のうち433品目（75.8%）が前年同月より値上がりしていました。値上がりした品目が7割を超える月は2022年6月から54か月続いています。1997年・2014年・2019年の消費税の引き上げのあとに7割を超えていた期間は、どれも12か月で終わっています。

総務省統計局の[消費者物価指数（CPI）](https://www.stat.go.jp/data/cpi/)は、家計が買う商品とサービスの値段を品目ごとに毎月調査しています。米・キャベツ・電気代・家賃・授業料・宿泊料などが1品目ずつ指数になっていて、2026年11月に前年同月の指数と比較できる品目は571あります。品目ごとに前年同月の指数と比較し、値上がりした品目の割合を集計すると、値上がりが一部の品目に限られているのか、ほとんどの品目に及んでいるのかが分かります。

## 値上がりした品目が7割を超える期間は、消費税の引き上げのあとは12か月で終わり、2022年6月からは54か月続いている

下の図は、品目ごとの指数を前年同月と比較し、値上がりした品目の割合を毎月出したものです。品目は、指数の分類コード（`item_code`）が1000以上のものです。1000未満のコードは「食料」「光熱・水道」のような品目をまとめた分類なので、集計に含めていません。指数が前年同月とまったく同じ品目は、値上がりした品目に入れていません。

1品目を1件として集計しているので、米も切り花も同じ重みです。家計の支出に占める割合で重み付けした総合指数の上昇率とは別の数字で、割合が高くても総合指数の上昇率が高いとは限りません。また、品目は5年ごとの基準改定で入れ替わり、比較できる品目の数は1971年1月が233、2026年11月が571です。

使っているのは2020年基準の指数です。総務省統計局は[2026年7月分から](https://www.stat.go.jp/data/cpi/2025/pdf/2025_sche.pdf)、品目を入れ替えた[2025年基準](https://www.stat.go.jp/data/cpi/2025/sokyu.html)の指数を公表しています。2026年7月以降の値上がりした品目の割合は、2025年基準の品目で集計すると、この記事の値と異なる場合があります。

```spec title="前年同月より指数が上がった品目の割合（全国、月次）"
{
  "plot": [
    {
      "mark": "line",
      "data": {
        "from": "monthly_share"
      },
      "x": "month",
      "y": "up_pct",
      "stroke": "#ef4444",
      "strokeWidth": 1.5,
      "tip": true
    },
    {
      "mark": "ruleY",
      "data": [
        {}
      ],
      "y": 70,
      "stroke": "#64748b",
      "strokeWidth": 1,
      "strokeDasharray": "6,4"
    },
    {
      "mark": "text",
      "data": [
        {
          "text_value": "7割"
        }
      ],
      "y": 70,
      "fill": "#64748b",
      "text": "text_value",
      "fontSize": 11,
      "textAnchor": "middle"
    }
  ],
  "xLabel": "年月",
  "yLabel": "値上がりした品目の割合（%）",
  "yGrid": true,
  "yDomain": [
    0,
    100
  ],
  "yZero": true
}
```

値上がりした品目の割合が基準以上の月が12か月以上続いた期間を並べたのが次の表です。基準は6割・7割・8割の3通りです。

```sql id=monthly_share
-- 品目（cat01 が 1000 以上）ごとに前年同月の指数と比べ、値上がりした品目と値下がりした品目を数える
WITH m AS (
  SELECT item_code, year, CAST(regexp_extract(time_name, '年([0-9]+)月', 1) AS INTEGER) AS mon, TRY_CAST(value AS DOUBLE) AS v
  FROM e_stat.cpi.price_indexes_by_item
  WHERE tab_name = '指数' AND area_name = '全国' AND time_name LIKE '%月' AND item_code >= '1000'
    AND TRY_CAST(value AS DOUBLE) IS NOT NULL AND year <= 2026
)
SELECT make_date(a.year, a.mon, 1) AS month, a.year, a.mon,
  COUNT(*) AS items,
  COUNT(*) FILTER (WHERE a.v > b.v) AS up_items,
  COUNT(*) FILTER (WHERE a.v < b.v) AS down_items,
  ROUND(100.0 * COUNT(*) FILTER (WHERE a.v > b.v) / COUNT(*), 1) AS up_pct,
  ROUND(100.0 * COUNT(*) FILTER (WHERE a.v < b.v) / COUNT(*), 1) AS down_pct
FROM m a
JOIN m b ON a.item_code = b.item_code AND b.year = a.year - 1 AND b.mon = a.mon
WHERE make_date(a.year, a.mon, 1) <= DATE '2026-11-01'
GROUP BY a.year, a.mon
ORDER BY a.year, a.mon
```

```sql id=total_yoy
-- 総合指数（0001）の前年同月比。品目と同じく接続した指数どうしで比べる（プロットはしない）
WITH t AS (
  SELECT year, CAST(regexp_extract(time_name, '年([0-9]+)月', 1) AS INTEGER) AS mon, TRY_CAST(value AS DOUBLE) AS v
  FROM e_stat.cpi.price_indexes_by_item
  WHERE tab_name = '指数' AND area_name = '全国' AND time_name LIKE '%月' AND item_code = '0001'
    AND TRY_CAST(value AS DOUBLE) IS NOT NULL AND year <= 2026
)
SELECT a.year, a.mon, 100 * (a.v / b.v - 1) AS yoy
FROM t a
JOIN t b ON b.year = a.year - 1 AND b.mon = a.mon
ORDER BY a.year, a.mon
```

```sql id=streaks
-- 値上がりした品目の割合が基準（6割・7割・8割）以上の月が12か月以上続いた期間（丸める前の割合で判定）
WITH s AS (
  SELECT year * 12 + mon - 1 AS k, year, mon, 100.0 * up_items / items AS up, up_pct FROM monthly_share
),
th AS (SELECT * FROM (VALUES (60), (70), (80)) AS v(threshold)),
f AS (
  SELECT th.threshold, s.k, s.year, s.mon, s.up_pct, s.k - ROW_NUMBER() OVER (PARTITION BY th.threshold ORDER BY s.k) AS g
  FROM s, th
  WHERE s.up >= th.threshold
),
runs AS (
  SELECT threshold, g, MIN(k) AS k0, MAX(k) AS k1, COUNT(*) AS months, MAX(up_pct) AS up_pct_max FROM f GROUP BY threshold, g HAVING COUNT(*) >= 12
)
SELECT r.threshold,
  printf('%d年%d月', r.k0 // 12, r.k0 % 12 + 1) AS start_month,
  printf('%d年%d月', r.k1 // 12, r.k1 % 12 + 1) AS end_month,
  r.months,
  r.up_pct_max,
  ROUND(AVG(t.yoy), 1) AS cpi_yoy_avg,
  ROUND(MAX(t.yoy), 1) AS cpi_yoy_max,
  r.k0 AS start_key
FROM runs r
JOIN total_yoy t ON t.year * 12 + t.mon - 1 BETWEEN r.k0 AND r.k1
GROUP BY r.threshold, r.k0, r.k1, r.months, r.up_pct_max
ORDER BY r.threshold, r.k0
```

```sql id=table_1
SELECT threshold AS "基準（%）", start_month AS 始まり, end_month AS 終わり, months AS 月数, up_pct_max AS "値上がりした品目の割合の最高（%）", cpi_yoy_avg AS "総合指数の前年同月比の平均（%）", cpi_yoy_max AS "総合指数の前年同月比の最大（%）" FROM streaks ORDER BY threshold, start_month
```

```spec
{
  "input": "table",
  "from": "table_1"
}
```

7割の基準では、1997年4月・2014年4月・2019年10月から始まった期間はどれもちょうど12か月で終わっています。いずれも消費税が引き上げられた月です。消費者物価指数は消費税を含んだ値段で調べているので（[2020年基準 消費者物価指数の解説](https://www.stat.go.jp/data/cpi/2020/kaisetsu/pdf/1.pdf)）、税率が上がると課税される品目の指数が一斉に上がり、前年同月との比較にその差が出るのは12か月の間だけです。1989年4月の消費税の導入から始まった期間は、導入から1年を過ぎても1992年6月まで続き、39か月になりました。

2022年6月からの期間は54か月で、2026年11月の時点でまだ続いています。比較できる1971年1月以降で、7割の基準でこれより長いのは1972年11月から1978年4月までの66か月だけです。1979年11月から1983年7月までの45か月や、1989年4月からの39か月よりも長くなっています。1971年1月から1972年9月までの21か月は、最初の月にすでに7割を超えていたので、始まりが1971年1月より前だった可能性があります。基準を6割に下げると2022年以降の期間は2022年2月からの58か月になり、これを上回るのは186か月の期間だけです。この期間は、比較できる最初の月の1971年1月にすでに6割を超えていて、1986年6月まで続きました。

一方で、8割の基準では2022年以降の期間は2023年2月から2024年1月までの12か月で、2014年4月からの期間と同じ長さです。7割の基準で見た期間中の最高も、2022年6月からの期間は2023年9月の86.6%で、2014年4月からの期間の91.1%を下回ります。2022年以降の値上がりは、2014年の消費税の引き上げのときより多くの品目に一度に及んだわけではありません。2014年と違うのは、7割を超える状態が12か月を過ぎても続いている点です。

基準を1%刻みで動かした結果が次の表です。60〜70%のどこに基準を置いても、2022年からの期間は54〜58か月続いていて、消費税が引き上げられた1997年4月・2014年4月・2019年10月から始まった期間（最長でも27か月、64%以上では最長でも12か月）の2倍以上です。ただし、2026年2〜5月の値上がりした品目の割合は70.2〜71.0%まで下がりました。基準を71%にすると2022年からの期間は2026年1月で、72%にすると2025年12月で途切れます。7割の基準でも、2026年5月は573品目のうち402品目で、1品目少なければ7割を割っていました。

```sql id=threshold_sensitivity
-- 基準を60〜75%で1%ずつ動かし、2023年9月を含む連続期間・消費税が引き上げられた月から始まった期間・2021年までに終わった期間の長さを比べる（丸める前の割合で判定）
WITH s AS (
  SELECT year * 12 + mon - 1 AS k, 100.0 * up_items / items AS up FROM monthly_share
),
th AS (SELECT range AS threshold FROM range(60, 76)),
f AS (
  SELECT th.threshold, s.k, s.k - ROW_NUMBER() OVER (PARTITION BY th.threshold ORDER BY s.k) AS g
  FROM s, th
  WHERE s.up >= th.threshold
),
runs AS (
  SELECT threshold, MIN(k) AS k0, MAX(k) AS k1, COUNT(*) AS months FROM f GROUP BY threshold, g
)
SELECT threshold,
  printf('%d年%d月', MAX(k0) FILTER (WHERE 2023 * 12 + 8 BETWEEN k0 AND k1) // 12, MAX(k0) FILTER (WHERE 2023 * 12 + 8 BETWEEN k0 AND k1) % 12 + 1) AS cur_start,
  printf('%d年%d月', MAX(k1) FILTER (WHERE 2023 * 12 + 8 BETWEEN k0 AND k1) // 12, MAX(k1) FILTER (WHERE 2023 * 12 + 8 BETWEEN k0 AND k1) % 12 + 1) AS cur_end,
  MAX(months) FILTER (WHERE 2023 * 12 + 8 BETWEEN k0 AND k1) AS cur_months,
  MAX(months) FILTER (WHERE k0 IN (1997 * 12 + 3, 2014 * 12 + 3, 2019 * 12 + 9)) AS tax_max,
  MAX(months) FILTER (WHERE k1 < 2022 * 12) AS prior_max,
  printf('%d年%d月', ARG_MAX(k0, months) FILTER (WHERE k1 < 2022 * 12) // 12, ARG_MAX(k0, months) FILTER (WHERE k1 < 2022 * 12) % 12 + 1) AS prior_start
FROM runs
GROUP BY threshold
ORDER BY threshold
```

```sql id=table_2
SELECT threshold AS "基準（%）", cur_start AS "2023年9月を含む期間の始まり", cur_end AS 終わり, cur_months AS 月数, tax_max AS "消費税の引き上げ（1997年・2014年・2019年）の月から始まった期間の最長（月数）", prior_max AS "2021年までに終わった期間の最長（月数）", prior_start AS その始まり FROM threshold_sensitivity ORDER BY threshold
```

```spec
{
  "input": "table",
  "from": "table_2"
}
```

指数から計算した総合指数の前年同月比は、2022年6月からの期間で平均2.8%、最大でも4.4%です。小数第1位までの指数から計算しているので、公表されている前年同月比とわずかに違う場合があります。1972年11月からの66か月の平均12.1%と比較すると4分の1以下で、1989年4月からの期間の平均2.9%とほぼ同じです。7割を超える期間の長さは1972年11月からの期間に次ぎますが、総合指数の上昇率は当時ほど高くありません。

## 2019年以降で値上がりした品目の割合が最も高かったのは2023年9月の86.6%で、2026年は7割台で推移している

2019年以降の月を、値上がりした品目と値下がりした品目の割合に分けて並べました。

```spec title="前年同月より指数が上がった品目と下がった品目の割合（全国、2019年1月〜2026年11月）"
{
  "plot": [
    {
      "mark": "line",
      "data": {
        "from": "recent_share"
      },
      "x": "month",
      "y": "up_pct",
      "stroke": {
        "sql": "'値上がりした品目'"
      },
      "tip": true
    },
    {
      "mark": "dot",
      "data": {
        "from": "recent_share"
      },
      "x": "month",
      "y": "up_pct",
      "tip": true,
      "fill": {
        "sql": "'値上がりした品目'"
      }
    },
    {
      "mark": "line",
      "data": {
        "from": "recent_share"
      },
      "x": "month",
      "y": "down_pct",
      "stroke": {
        "sql": "'値下がりした品目'"
      },
      "tip": true
    },
    {
      "mark": "dot",
      "data": {
        "from": "recent_share"
      },
      "x": "month",
      "y": "down_pct",
      "tip": true,
      "fill": {
        "sql": "'値下がりした品目'"
      }
    },
    {
      "legend": "color"
    }
  ],
  "colorDomain": [
    "値上がりした品目",
    "値下がりした品目"
  ],
  "colorRange": [
    "#ef4444",
    "#3b82f6"
  ],
  "colorLabel": null,
  "xLabel": "年月",
  "yLabel": "品目の割合（%）",
  "yGrid": true,
  "yDomain": [
    0,
    100
  ]
}
```

2019年以降で値上がりした品目の割合が最も高かったのは2023年9月の86.6%です。その後は下がり、2026年は5月に70.2%まで下がったあと、11月は75.8%に戻りました。値下がりした品目の割合は2023年9月の7.5%から2026年5月の24.4%まで増え、11月は19.4%です。

## 2026年11月に値下がり幅が大きかった品目は、教育・保育の料金と米・野菜が多い

2026年11月に前年同月より指数が下がった111品目のうち、下がり幅の大きい15品目です。

```sql id=falling_items
-- 2026年11月に前年同月より指数が下がった品目のうち、下がり幅の大きい15品目
WITH m AS (
  SELECT item_code, SUBSTR(item_name, 6) AS item, year, TRY_CAST(value AS DOUBLE) AS v
  FROM e_stat.cpi.price_indexes_by_item
  WHERE tab_name = '指数' AND area_name = '全国' AND time_name IN ('2025年11月', '2026年11月') AND item_code >= '1000'
    AND TRY_CAST(value AS DOUBLE) IS NOT NULL
)
SELECT a.item, b.v AS idx_2025_11, a.v AS idx_2026_11, ROUND(100 * (a.v / b.v - 1), 1) AS change_pct
FROM m a
JOIN m b ON a.item_code = b.item_code AND a.year = 2026 AND b.year = 2025
WHERE a.v < b.v
ORDER BY change_pct, a.item_code
LIMIT 15
```

```sql id=table_3
SELECT item AS 品目, idx_2025_11 AS "2025年11月の指数", idx_2026_11 AS "2026年11月の指数", change_pct AS "前年同月比（%）" FROM falling_items
```

```spec
{
  "input": "table",
  "from": "table_3"
}
```

下がり幅が最も大きいのは学校給食（小学校）で、指数は78.3から1.5になりました。15品目のうち4品目は、学校給食（小学校・中学校）・私立高校の授業料（81.1→25.3）・保育所保育料といった教育や保育の料金です。ほかは、うるち米2品目と、たまねぎ・トマト・にんじんなどの野菜6品目が多く、パスポート取得料（99.4→55.6）も入っています。

米類の指数は2020年以降では2025年11月の223.4が最も高く、2026年11月には149.3まで下がりました。12か月続けて下がり、下げ幅は3割を超えましたが、2020年の平均よりはまだ5割近く高い水準です。

```spec title="米類の指数（全国、2020年=100）"
{
  "plot": [
    {
      "mark": "line",
      "data": {
        "from": "rice_monthly"
      },
      "x": "month",
      "y": "idx",
      "stroke": "#f97316",
      "tip": true
    },
    {
      "mark": "dot",
      "data": {
        "from": "rice_monthly"
      },
      "x": "month",
      "y": "idx",
      "tip": true,
      "fill": "#f97316"
    }
  ],
  "xLabel": "年月",
  "yLabel": "指数（2020年=100）",
  "yGrid": true
}
```

## 販売価格の改定を担当する人が読むとき

- 消費者向けの商品やサービスの値上げを検討するときは、近い品目の指数を前年同月と比較します。2026年11月は、571品目のうち75.8%が値上がり、19.4%が値下がり、4.7%が横ばいでした。自社の商品に近い品目が値上がりしていれば、その品目の上昇率を自社の値上げ幅の目安にできます。値下がりした19.4%に入っていれば、値上げすると市場の値段との差が広がるので、改定の時期や幅を見直す材料になります
- 値上がりした品目の割合が7割を超える状態は、消費税の引き上げのあとは12か月で終わりましたが、2022年6月からは54か月続きました。ただし2026年5月は573品目のうち402品目で、1品目少なければ7割を割っていました。価格改定の担当者は、毎月の公表のあとにこの割合を確認し、7割を下回る月が続いたら、値上げする商品を仕入れ値の上がった商品に絞るかどうかを検討できます。値上がりしていない品目が増えるほど、自社だけが値上げする場面が増えると考えられるためです

## データの出典

本記事は総務省統計局の[消費者物価指数（CPI）](https://www.stat.go.jp/data/cpi/)の全国の月次の指数（2020年=100）を 2026-12-26 時点で集計しています。対象は2026年11月分までです。

Queriaは e-Stat などの官公庁のオープンデータを、列名・単位・文字コードを統一し、テーブルと列の説明を付けて公開しています。本記事で使った[消費者物価指数テーブル](/datasets/queria/e_stat/cpi/price_indexes_by_item)から、自社の商品やサービスに近い品目の指数を月ごとに確認できます。

```sql id=recent_share
SELECT month, up_pct, down_pct FROM monthly_share WHERE year >= 2019 ORDER BY year, mon
```

```sql id=rice_monthly
SELECT make_date(year, CAST(regexp_extract(time_name, '年([0-9]+)月', 1) AS INTEGER), 1) AS month, TRY_CAST(value AS DOUBLE) AS idx
FROM e_stat.cpi.price_indexes_by_item
WHERE tab_name = '指数' AND area_name = '全国' AND item_code = '0004' AND time_name LIKE '%月'
  AND TRY_CAST(value AS DOUBLE) IS NOT NULL AND year BETWEEN 2020 AND 2026
  AND make_date(year, CAST(regexp_extract(time_name, '年([0-9]+)月', 1) AS INTEGER), 1) <= DATE '2026-11-01'
ORDER BY month
```
