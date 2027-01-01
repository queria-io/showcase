---
format: 2
title: 男子の中1の平均身長は1990年代後半より1.4cm高くなり、高1までに伸びる幅は16.0cmから14.7cmに縮んだ
description: 学校保健統計調査で中1と高1の平均身長の差を集計しました。男子の差は1996〜2000年度の16.0cmから2024・2025年度は14.7cmになり、中1の平均は1.4cm高くなりました。
ogDescription: 男子の中1と高1の平均身長の差は、1996〜2000年度の16.0cmから2024・2025年度は14.7cmになりました。中1は1.4cm高くなり、高1はほぼ同じです。
publishedAt: 2026-12-23
author:
  name: UD
  url: https://udus.dev
tags:
  - 身長
  - 中学生
  - 学校保健統計調査
datasets:
  - queria/e_stat as e_stat
sources:
  - title: 学校保健統計調査
    url: https://www.mext.go.jp/b_menu/toukei/chousa05/hoken/1268826.htm
    publisher: 文部科学省
  - title: 学校保健統計調査 令和7年度の結果の概要
    url: https://www.mext.go.jp/content/20260213-mxt_chousa01-000046876_1.pdf
    publisher: 文部科学省
agentHint: 担当する県の男子と女子について、中1・中2・中3・高1の平均身長を1996〜2000年度、2015〜2019年度、2024・2025年度の3つの期間で出して、全国との差がどう変わったかを比べて
socialAnnounce: |-
  男子の中1と高1の平均身長の差は、1990年代後半の16.0cmからいまは14.7cmです。中1が1.4cm高くなり、高1はほぼ同じです。

  中学の制服のサイズ設計に。Queriaは行政のオープンデータを業務で使える形に整えて公開しています
---

男子の中1（12歳）と高1（15歳）の平均身長の差は、1996〜2000年度の平均で16.0cm、2024・2025年度の平均で14.7cmでした。1.3cm縮んでいます。中1の平均身長が152.5cmから153.9cmへ1.4cm高くなった一方、高1の平均身長は168.5cmと168.6cmでほとんど変わっていません。中学に入学する時点で背が高くなり、入学したあとに伸びる分が減っています。変化の多くは2019年度より後に起きていて、中1の平均が高くなった1.4cmのうち1.2cmは、2015〜2019年度の平均から2024・2025年度の平均までの上昇です。

使ったのは、文部科学省の[学校保健統計調査](https://www.mext.go.jp/b_menu/toukei/chousa05/hoken/1268826.htm)です。学校の健康診断で測った身長と体重を、5歳から17歳まで1歳ごと、都道府県別・男女別に平均した値で、Queriaでは `e_stat` の `school_health.height_and_weight_by_age_and_prefecture_annual` として1996年度から公開しています。年齢は各年度の4月1日時点の満年齢なので、12歳は中1、15歳は高1、17歳は高3にあたります。この記事で「伸びる幅」と呼ぶのは、同じ年度の高1と中1の平均身長の差です。同じ生徒を3年間追った値ではありません。

この記事は中学の制服や体操服のサイズを決める、学生服メーカーと販売店の商品企画の担当者に向けて書いています。

## 中1と高1の差は、2015〜2019年度に15.6cm、2024・2025年度に14.7cmになった

男子の中1と高1の平均身長の差を、年度ごとに集計しました。2020年度は[新型コロナウイルス感染症の影響で測定の時期が年度末まで延びました](https://www.mext.go.jp/content/20210728-mxt_chousa01-000013187_1.pdf)。2020〜2023年度の値は調査時期の異なる数値を含み、文部科学省が[ほかの年度と比較できない](https://www.mext.go.jp/content/20260213-mxt_chousa01-000046876_1.pdf)としているため、図と集計から除いています。

```sql id=trend
-- 男子の中1（12歳）と高1（15歳）の平均身長の差。2020〜2023年度は測定時期が違うので NULL にして線を切る
SELECT year,
  CASE WHEN year BETWEEN 2020 AND 2023 THEN NULL
    ELSE ROUND(MAX(height_mean) FILTER (WHERE age = 15) - MAX(height_mean) FILTER (WHERE age = 12), 1) END AS gap_cm
FROM e_stat.school_health.height_and_weight_by_age_and_prefecture_annual
WHERE area_code = '00000' AND sex = '男' AND year BETWEEN 1996 AND 2025
GROUP BY year
ORDER BY year
```

```spec title="男子の中1と高1の平均身長の差（全国、cm）"
plot:
  - mark: line
    data: { from: trend }
    x: year
    y: gap_cm
    stroke: "var(--queria-main)"
    strokeWidth: 2
  - mark: dot
    data: { from: trend }
    x: year
    y: gap_cm
    fill: "var(--queria-main)"
    r: 3
    tip: true
xLabel: 年度
xTickFormat: d
yLabel: 高1の平均身長 − 中1の平均身長（cm）
yDomain: [14, 17]
yGrid: true
marginTop: 36
height: 360
```

1996年度に16.3cmだった差は、1998年度から2016年度まで15.5〜16.0cmの間にあり、2019年度は15.5cmでした。2024年度は14.6cm、2025年度は14.8cmで、比較できる26の年度の中で最も小さい2つの値です。1996〜2000年度の平均から縮んだ1.3cmのうち、0.9cmは2015〜2019年度の平均より後に縮んだ分です。

中1・高1・高3の平均身長を、男女別に3つの期間で比べます。

```sql id=heights
-- 全国の平均身長を3つの期間で平均する。各年度の値を同じ重みで平均している
WITH p AS (
  SELECT sex,
    CASE WHEN year BETWEEN 1996 AND 2000 THEN 1 WHEN year BETWEEN 2015 AND 2019 THEN 2 ELSE 3 END AS period,
    AVG(height_mean) FILTER (WHERE age = 12)::DECIMAL(8, 3) AS h12,
    AVG(height_mean) FILTER (WHERE age = 15)::DECIMAL(8, 3) AS h15,
    AVG(height_mean) FILTER (WHERE age = 17)::DECIMAL(8, 3) AS h17
  FROM e_stat.school_health.height_and_weight_by_age_and_prefecture_annual
  WHERE area_code = '00000'
    AND (year BETWEEN 1996 AND 2000 OR year BETWEEN 2015 AND 2019 OR year IN (2024, 2025))
  GROUP BY ALL
)
SELECT sex AS "性別",
  CASE period WHEN 1 THEN '1996〜2000年度' WHEN 2 THEN '2015〜2019年度' ELSE '2024・2025年度' END AS "期間",
  ROUND(h12, 1)::DOUBLE AS "中1（cm）", ROUND(h15, 1)::DOUBLE AS "高1（cm）", ROUND(h17, 1)::DOUBLE AS "高3（cm）",
  ROUND(h15 - h12, 1)::DOUBLE AS "高1と中1の差（cm）"
FROM p
ORDER BY sex DESC, period
```

```spec
input: table
from: heights
```

男子は、中1が152.5cmから153.9cmへ高くなり、高3は170.9cmから170.7cmへわずかに低くなりました。高3の身長はほとんど変わらず、中学に入る前に伸び終えている分が増えたことになります。女子の中1と高1の差も5.3cmから4.7cmに縮みましたが、縮み方は男子の半分以下です。女子は中1が0.3cm高くなり、高1が0.3cm低くなった結果で、高1がほぼ同じ男子とは内訳が違います。

## 中1より後の1年ごとの伸びは、3つの学年とも減った

同じ学年を1年追った伸びも確認します。たとえば2024年度の中1と2025年度の中2は同じ学年なので、2つの平均の差は、その学年が1年で伸びた分にあたります。1996〜2000年度から翌年度までの伸びの平均と、2024年度から2025年度の伸びを並べました。

```sql id=yearly
-- 同じ学年を1年追った平均身長の伸び（男子・全国）
WITH g AS (
  SELECT a.age, a.year, b.height_mean - a.height_mean AS gain
  FROM e_stat.school_health.height_and_weight_by_age_and_prefecture_annual a
  JOIN e_stat.school_health.height_and_weight_by_age_and_prefecture_annual b
    ON b.area_code = a.area_code AND b.sex = a.sex AND b.age = a.age + 1 AND b.year = a.year + 1
  WHERE a.area_code = '00000' AND a.sex = '男' AND a.age BETWEEN 11 AND 14
    AND (a.year BETWEEN 1996 AND 2000 OR a.year = 2024)
), t AS (
  SELECT age, AVG(gain) FILTER (WHERE year <= 2000)::DECIMAL(8, 3) AS old_gain,
    AVG(gain) FILTER (WHERE year = 2024)::DECIMAL(8, 3) AS new_gain
  FROM g GROUP BY age
)
SELECT CASE age WHEN 11 THEN '小6から中1' WHEN 12 THEN '中1から中2' WHEN 13 THEN '中2から中3'
    WHEN 14 THEN '中3から高1' ELSE '中1から高1の合計' END AS "学年",
  ROUND(old_gain, 1)::DOUBLE AS "1996〜2000年度から（cm）",
  ROUND(new_gain, 1)::DOUBLE AS "2024年度から（cm）",
  ROUND(new_gain - old_gain, 1)::DOUBLE AS "差（cm）"
FROM (
  SELECT * FROM t
  UNION ALL
  SELECT 99, SUM(old_gain), SUM(new_gain) FROM t WHERE age >= 12
)
ORDER BY age
```

```spec
input: table
from: yearly
```

小6から中1への伸びは7.5cmから7.8cmに増え、中1より後の伸びは3つの学年とも減っています。減り方は中1から中2が0.3cm、中2から中3が0.6cm、中3から高1が0.7cmです。中1から高1までの3年分を足すと16.2cmから14.6cmになり、同じ年度の学年どうしを比べた16.0cmと14.7cmに近い値です。

## 都道府県別でも縮み、北海道・東北と沖縄は入学後の伸びが小さい

都道府県ごとに、男子の中1と高1の差を1996〜2000年度と2024・2025年度で比べました。県は北から順に並べています。

```sql id=pref
-- 都道府県別の男子の中1と高1の平均身長の差（2つの期間）
WITH p AS (
  SELECT area_code, area_name, (year >= 2024) AS recent,
    AVG(height_mean) FILTER (WHERE age = 12) AS h12, AVG(height_mean) FILTER (WHERE age = 15) AS h15
  FROM e_stat.school_health.height_and_weight_by_age_and_prefecture_annual
  WHERE area_code <> '00000' AND sex = '男' AND (year BETWEEN 1996 AND 2000 OR year IN (2024, 2025))
  GROUP BY ALL
)
SELECT area_code, area_name,
  ROUND((MAX(h15 - h12) FILTER (WHERE NOT recent))::DECIMAL(8, 3), 1)::DOUBLE AS gap_old,
  ROUND((MAX(h15 - h12) FILTER (WHERE recent))::DECIMAL(8, 3), 1)::DOUBLE AS gap_new,
  ROUND((MAX(h12) FILTER (WHERE recent))::DECIMAL(8, 3), 1)::DOUBLE AS h12_new,
  (MAX(h15 - h12) FILTER (WHERE recent) - MAX(h15 - h12) FILTER (WHERE NOT recent))::DECIMAL(8, 3) AS chg,
  (MAX(h12) FILTER (WHERE recent) - MAX(h12) FILTER (WHERE NOT recent))::DECIMAL(8, 3) AS h12_chg
FROM p
GROUP BY area_code, area_name
ORDER BY MAX(h15 - h12) FILTER (WHERE recent), area_code
```

```sql id=pref_points
-- 図の点。1県2行の縦持ち
SELECT area_name, '1996〜2000年度' AS period, gap_old AS gap_cm FROM pref
UNION ALL
SELECT area_name, '2024・2025年度', gap_new FROM pref
```

```spec title="都道府県別の男子の中1と高1の平均身長の差（cm）"
plot:
  - mark: link
    data: { from: pref }
    x1: gap_old
    x2: gap_new
    y1: area_name
    y2: area_name
    stroke: "var(--queria-quiet)"
    strokeWidth: 2
  - mark: dot
    data: { from: pref_points }
    x: gap_cm
    y: area_name
    fill: period
    r: 4
    tip: true
  - legend: color
colorDomain: ["1996〜2000年度", "2024・2025年度"]
colorRange: ["var(--queria-quiet)", "var(--queria-main)"]
colorLabel: null
xLabel: 高1の平均身長 − 中1の平均身長（cm）
xGrid: true
yLabel: null
yDomain: [北海道, 青森県, 岩手県, 宮城県, 秋田県, 山形県, 福島県, 茨城県, 栃木県, 群馬県, 埼玉県, 千葉県, 東京都, 神奈川県, 新潟県, 富山県, 石川県, 福井県, 山梨県, 長野県, 岐阜県, 静岡県, 愛知県, 三重県, 滋賀県, 京都府, 大阪府, 兵庫県, 奈良県, 和歌山県, 鳥取県, 島根県, 岡山県, 広島県, 山口県, 徳島県, 香川県, 愛媛県, 高知県, 福岡県, 佐賀県, 長崎県, 熊本県, 大分県, 宮崎県, 鹿児島県, 沖縄県]
marginLeft: 80
height: 900
```

```sql id=pref_count
-- 差が縮んだ県と中1の平均身長が高くなった県の数（プロットはしない）。noise_sd は県の値の年ごとの揺れ
WITH y AS (
  SELECT area_code, year, MAX(height_mean) FILTER (WHERE age = 15) - MAX(height_mean) FILTER (WHERE age = 12) AS gap
  FROM e_stat.school_health.height_and_weight_by_age_and_prefecture_annual
  WHERE area_code <> '00000' AND sex = '男' AND year BETWEEN 2004 AND 2019
  GROUP BY ALL
)
SELECT COUNT(*) AS prefs, COUNT(*) FILTER (WHERE chg < 0) AS shrunk, COUNT(*) FILTER (WHERE h12_chg > 0) AS taller_12,
  COUNT(*) FILTER (WHERE chg <= -1) AS shrunk_1cm,
  (SELECT ROUND(AVG(s), 1) FROM (SELECT STDDEV(gap) AS s FROM y GROUP BY area_code)) AS noise_sd
FROM pref
```

2つの期間の平均で比べると、47都道府県すべてで差が縮み、中1の平均身長が高くなりました。ただし、学校保健統計調査は標本調査で、1つの県の差は年によって0.5cmほど上下します。岐阜県・鳥取県・佐賀県（0.4〜0.6cm）のように縮み方が小さい県は、縮んだとは言い切れません。1cm以上縮んだのは35都府県です。

県をまとめた地方別では、北海道・東北と沖縄県の伸びが、3つの期間とも、ほかのどの地方より小さくなっています。下の表の「中1の平均」は2024・2025年度の値で、「差」は高1と中1の平均身長の差（cm）を年度の期間ごとに示しています。

```sql id=region
-- 地方別の男子の平均身長と、中1と高1の差。地方の値は都道府県の値の単純平均
WITH p AS (
  SELECT area_code,
    CASE WHEN area_code <= '07000' THEN '北海道・東北' WHEN area_code <= '14000' THEN '関東'
      WHEN area_code <= '23000' THEN '中部' WHEN area_code <= '30000' THEN '近畿（三重県を含む）'
      WHEN area_code <= '35000' THEN '中国' WHEN area_code <= '39000' THEN '四国'
      WHEN area_code = '47000' THEN '沖縄県' ELSE '九州' END AS region,
    CASE WHEN year BETWEEN 1996 AND 2000 THEN 1 WHEN year BETWEEN 2015 AND 2019 THEN 2 ELSE 3 END AS period,
    AVG(height_mean) FILTER (WHERE age = 12) AS h12, AVG(height_mean) FILTER (WHERE age = 15) AS h15
  FROM e_stat.school_health.height_and_weight_by_age_and_prefecture_annual
  WHERE area_code <> '00000' AND sex = '男'
    AND (year BETWEEN 1996 AND 2000 OR year BETWEEN 2015 AND 2019 OR year IN (2024, 2025))
  GROUP BY ALL
)
SELECT region AS "地方",
  ROUND((AVG(h12) FILTER (WHERE period = 3))::DECIMAL(8, 3), 1)::DOUBLE AS "中1の平均（cm）",
  ROUND((AVG(h15 - h12) FILTER (WHERE period = 1))::DECIMAL(8, 3), 1)::DOUBLE AS "差 1996〜2000",
  ROUND((AVG(h15 - h12) FILTER (WHERE period = 2))::DECIMAL(8, 3), 1)::DOUBLE AS "差 2015〜2019",
  ROUND((AVG(h15 - h12) FILTER (WHERE period = 3))::DECIMAL(8, 3), 1)::DOUBLE AS "差 2024・2025"
FROM p
GROUP BY region
ORDER BY AVG(h15 - h12) FILTER (WHERE period = 3)
```

```spec
input: table
from: region
```

北海道・東北と沖縄県では、伸びが小さい理由が違います。北海道・東北は中1の平均が154.9cmで地方別の最も高い値です。入学の時点で背が高く、そのあとの伸びが14.3cmにとどまります。沖縄県は中1の平均が153.3cmで全国の153.9cmより低く、入学後の伸びも14.1cmと小さいため、高1の平均も全国より低くなります。

## 制服のサイズは、入学時の構成と成長分の余裕を分けて見直せる

- 学生服メーカーの商品企画の担当者は、袖や裾の伸ばしなど成長分の余裕を決めたときの採寸データの年度を確認し、男子の中1から高1までの伸びが、2015〜2019年度のデータなら当時より0.9cm、1990年代後半のデータなら1.3cm小さい前提で見直せます
- 販売店の仕入れの担当者は、男子の中1の平均身長が2015〜2019年度より1.2cm高く、高1は0.3cmの差にとどまることから、サイズ構成の見直しを高校より中学の制服で先に行う判断ができます
- 北海道・東北の学校に納める担当者は、7道県とも中1の平均が全国の153.9cmより高いので、全国の構成より大きめのサイズを多く用意する検討ができます

ここまでの数字は平均で、1人ひとりの差は大きく残ります。2025年度の男子の身長の標準偏差は、中1が8.1cm、高1が5.9cmです。中1は、早く伸びる生徒とこれから伸びる生徒が同じ学年にいるため、高1よりばらつきが大きくなります。平均の変化に合わせてサイズの種類を減らすと、合わない生徒が出ます。

```sql id=spread
-- 2025年度の男子の身長の標準偏差（プロットはしない）
SELECT age, ROUND(height_standard_deviation::DECIMAL(8, 3), 1)::DOUBLE AS sd_cm
FROM e_stat.school_health.height_and_weight_by_age_and_prefecture_annual
WHERE area_code = '00000' AND sex = '男' AND year = 2025 AND age IN (12, 15)
ORDER BY age
```

## データの出典

文部科学省の[学校保健統計調査](https://www.mext.go.jp/b_menu/toukei/chousa05/hoken/1268826.htm)の都道府県別・年齢別の平均身長を、e-Stat から取得したデータを2026-12-23時点で集計しています。年はすべて年度です。

Queriaは、この調査の1996年度以降の結果を、年度・年齢・都道府県の列をそろえた1つの表で公開しています。年度ごとの統計表を集めて加工する手間をかけずに、記事で使った[身長と体重のテーブル](/datasets/queria/e_stat/school_health/height_and_weight_by_age_and_prefecture_annual)から、納入先の県の中1と高1の平均身長を確認できます。
