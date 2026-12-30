---
format: 2
title: 不登校の割合は2023年度に小中学生の3.72%で、都道府県別では宮城県の4.67%が最も高い
description: 2023年度の不登校の割合は小中学生の3.72%（34.6万人）で、小学校が2.14%、中学校が6.71%です。都道府県別では宮城県の4.67%が最も高く、福井県の2.66%が最も低くなっています。1991年度からの推移と47都道府県の順位、長期欠席の理由の内訳を集計しました。
publishedAt: 2026-02-28
updatedAt: 2026-12-30
author:
  name: UD
  url: https://udus.dev
tags:
  - 教育
  - 不登校
  - 都道府県
datasets:
  - queria/e_stat
sources:
  - title: 社会・人口統計体系
    url: https://www.e-stat.go.jp/statistics/00200502
    publisher: 総務省統計局
  - title: 児童生徒の問題行動・不登校等生徒指導上の諸課題に関する調査
    url: https://www.mext.go.jp/a_menu/shotou/seitoshidou/1302902.htm
    publisher: 文部科学省
  - title: 令和5年度 児童生徒の問題行動・不登校等生徒指導上の諸課題に関する調査結果
    url: https://www.mext.go.jp/content/20241031-mxt_jidou02-100002753_1_2.pdf
    publisher: 文部科学省
agentHint: 自分の都道府県の長期欠席を不登校・病気・その他に分けて、2003年度から2023年度まで年度ごとの割合を出し、全国と比較して
---

2023年度の不登校の割合は、小中学生全体で3.72%、およそ27人に1人です。人数は346,482人で、1991年度の66,817人の5.2倍になりました。学校別の割合は小学校が2.14%、中学校が6.71%です。都道府県別では宮城県の4.67%が最も高く、福井県の2.66%が最も低く、1.8倍の差があります。

教育委員会で指導主事やスクールカウンセラーの配置を検討する人に向けて、e-Stat「[社会・人口統計体系](https://www.e-stat.go.jp/statistics/00200502)」の都道府県別教育データから、不登校の推移と都道府県別の順位、長期欠席の理由の内訳を集計しました。このデータの不登校の人数は2023年度が最新です。2024年度と2025年度の人数は、文部科学省の[調査結果のページ](https://www.mext.go.jp/a_menu/shotou/seitoshidou/1302902.htm)で公表されています。

## 不登校の割合は2012年度の1.09%から2023年度の3.72%に上がった

不登校の人数には、小学校長期欠席児童数（不登校）（`E250802`）と中学校長期欠席生徒数（不登校）（`E350502`）を使います。1年度に30日以上欠席した小中学生のうち、病気や経済的理由による人を除き、心理的・社会的な要因などで登校しない、または登校したくてもできない状態の人が対象です。割合の分母は、小学校・中学校・義務教育学校・中等教育学校（前期課程）の在籍者数です。2006〜2014年度は中等教育学校の不登校の人数と在籍者数を、2016〜2018年度は義務教育学校の在籍者数を含まないので、文部科学省の公表値と0.01ポイント違う年度があります。

```spec
{
  "plot": [
    {
      "mark": "line",
      "data": { "from": "national_long" },
      "x": "year",
      "y": "rate",
      "stroke": "school"
    },
    {
      "mark": "dot",
      "data": { "from": "national_long" },
      "x": "year",
      "y": "rate",
      "fill": "school",
      "tip": true
    },
    { "legend": "color" }
  ],
  "colorDomain": ["中学校", "小中学校の合計", "小学校"],
  "colorRange": ["#ec4899", "#64748b", "#3b82f6"],
  "colorLabel": null,
  "xLabel": "年度",
  "xTickFormat": "d",
  "yLabel": "不登校の割合（%）",
  "yGrid": true
}
```

小中学生全体の割合は1991年度の0.47%から2001年度の1.23%まで上がり、その後は2012年度の1.09%まで、わずかに下がりました。2013年度からは毎年上がり、2023年度は3.72%です。中学校は2012年度の2.57%から6.71%に、小学校は0.31%から2.14%になりました。中学校の6.71%は、35人の学級なら1学級に2人強にあたります。

2020年度から2022年度の調査は、出席停止や忌引きなどの日数も含めて30日以上登校しなかった人を対象にしています。2023年度は、2019年度までと同じ欠席日数だけの数え方に戻りました（[令和5年度の調査結果](https://www.mext.go.jp/content/20241031-mxt_jidou02-100002753_1_2.pdf)）。数え方が同じ2019年度と2023年度を比較しても、割合は1.88%から3.72%に上がっています。

## 不登校の人数は34.6万人で、小学生は1991年度の10.3倍

人数の推移は次のとおりです。

```spec
{
  "plot": [
    {
      "mark": "line",
      "data": { "from": "national_long" },
      "x": "year",
      "y": "absent",
      "stroke": "school"
    },
    {
      "mark": "dot",
      "data": { "from": "national_long" },
      "x": "year",
      "y": "absent",
      "fill": "school",
      "tip": true
    },
    { "legend": "color" }
  ],
  "colorDomain": ["中学校", "小中学校の合計", "小学校"],
  "colorRange": ["#ec4899", "#64748b", "#3b82f6"],
  "colorLabel": null,
  "marginLeft": 60,
  "xLabel": "年度",
  "xTickFormat": "d",
  "yLabel": "不登校の人数（人）",
  "yGrid": true
}
```

1991年度から2023年度までに、小学校は12,645人から130,370人へ10.3倍、中学校は54,172人から216,112人へ4.0倍に増えました。2012年度からの11年間でも、小学校は6.1倍、中学校は2.4倍です。

人数が増えた2013年度以降には、不登校に関わる制度の変更もありました。2017年2月に、学校以外の場での学習への支援などを定めた教育機会確保法（[義務教育の段階における普通教育に相当する教育の機会の確保等に関する法律](https://laws.e-gov.go.jp/law/428AC1000000105)）が全面施行されました。文部科学省は2019年10月の[通知](https://www.mext.go.jp/a_menu/shotou/seitoshidou/1422155.htm)で、不登校の児童生徒への支援は「登校する」という結果だけを目標にしないと示しています。制度の変更が人数をどれだけ増やしたかは、この統計からは分かりません。

## 2023年度の都道府県別の割合は宮城県・沖縄県・長野県・島根県の順に高い

2023年度の不登校の割合を、47都道府県で高い順に並べました。破線は全国の3.72%です。

```spec
{
  "plot": [
    {
      "mark": "barX",
      "data": { "from": "pref_rank" },
      "x": "rate",
      "y": "area_name",
      "sort": { "y": "data" },
      "fill": "grp",
      "tip": true
    },
    { "mark": "ruleX", "data": [3.72], "stroke": "#64748b", "strokeDasharray": "4 4" },
    { "legend": "color" }
  ],
  "colorDomain": ["上位10", "中間", "下位10"],
  "colorRange": ["#3182bd", "#9ecae1", "#94a3b8"],
  "colorLabel": null,
  "marginLeft": 70,
  "xLabel": "不登校の割合（%）",
  "xGrid": true,
  "xZero": true,
  "yLabel": null,
  "height": 980
}
```

4.5%を超えるのは宮城県（4.67%）、沖縄県（4.65%）、長野県（4.63%）、島根県（4.56%）の4県です。低いのは福井県（2.66%）、岡山県（2.87%）、岩手県（2.97%）の順で、この3県は3%を下回ります。

愛知県・神奈川県・大阪府・東京都は上位10に入っていません。愛知県が3.98%で11位、神奈川県が3.68%で22位、大阪府が3.63%で26位、東京都が3.60%で27位です。千葉県（3.19%）と埼玉県（3.15%）は下位10に入ります。

## 2023年度の不登校の割合が46位の岡山県は、長期欠席の割合では13位

不登校は、長期欠席を理由で分けた区分の1つです。同じ県の長期欠席を不登校・病気・その他に分け、長期欠席の割合が高い順に並べました。病気は `E250801` と `E350501`、長期欠席の合計は `E2508` と `E3505` で、「経済的理由・その他」は合計から不登校と病気を引いた人数です。

```spec
{
  "plot": [
    {
      "mark": "barX",
      "data": { "from": "pref_reason" },
      "x": "value",
      "y": "area_name",
      "sort": { "y": "data" },
      "fill": "reason",
      "order": ["不登校", "病気", "経済的理由・その他"],
      "tip": true
    },
    { "legend": "color" }
  ],
  "colorDomain": ["不登校", "病気", "経済的理由・その他"],
  "colorRange": ["#3182bd", "#f59e0b", "#94a3b8"],
  "colorLabel": null,
  "marginLeft": 70,
  "xLabel": "小中学生に占める割合（%）",
  "xGrid": true,
  "xZero": true,
  "yLabel": null,
  "height": 980
}
```

岡山県は不登校の割合が2.87%で46位ですが、長期欠席の割合は5.65%で13位です。長期欠席のうち不登校に分類された人は50.9%で、47都道府県で最も低くなっています。反対に島根県は不登校の割合が4位、長期欠席の割合は5.04%で25位で、長期欠席の90.5%が不登校に分類されています。長期欠席の順位のほうが10以上高いのは9府県で、差の大きい順に岡山県、高知県（不登校33位、長期欠席8位）、千葉県（40位、16位）、大阪府（26位、6位）、奈良県（19位、2位）、埼玉県（42位、26位）、茨城県（17位、3位）、鹿児島県（30位、17位）、滋賀県（34位、24位）です。

文部科学省の[用語の解説](https://www.mext.go.jp/b_menu/toukei/chousa01/shidou/yougo/1267642.htm)では、医療機関の指示がなくても、本人の周囲の人が適切と判断した自宅療養は「病気」に入ります。病気と不登校のどちらに分類するかは判断によって変わりうるので、県どうしの不登校の割合の差には、欠席する子どもの多さの差に加えて、分類の差が含まれている可能性があります。

## 2003年度からの上がり幅は沖縄県の3.65ポイントが最も大きい

2003年度と2023年度の不登校の割合を比較し、上がり幅の大きい15道県を選び、2023年度の割合が高い順に並べました。

```spec
{
  "plot": [
    {
      "mark": "barX",
      "data": { "from": "rate_change_long" },
      "x": "value",
      "y": "area_name",
      "sort": { "y": "data" },
      "fill": "part",
      "order": ["2003年度", "2023年度までの増加"],
      "tip": true
    },
    { "legend": "color" }
  ],
  "colorDomain": ["2003年度", "2023年度までの増加"],
  "colorRange": ["#94a3b8", "#3182bd"],
  "colorLabel": null,
  "marginLeft": 70,
  "xLabel": "不登校の割合（%）",
  "xGrid": true,
  "xZero": true,
  "yLabel": null,
  "height": 360
}
```

沖縄県は1.00%から4.65%へ3.65ポイント上がりました。宮城県（3.52ポイント）、長野県（3.43ポイント）、静岡県（3.32ポイント）、北海道（3.30ポイント）が続きます。2003年度の割合は沖縄県と静岡県が1.00%、北海道が0.86%で、当時の全国の1.15%より低い水準でした。

## いじめの認知件数が多い県ほど不登校の割合が高い、という関係は見られない

都道府県別のいじめ認知件数（`E9502`）を小中学生100人あたりに直し、不登校の割合と並べました。認知件数には高等学校と特別支援学校の分も含まれるので、県どうしの比較にだけ使える値です。

```spec
{
  "plot": [
    {
      "mark": "dot",
      "data": { "from": "pref" },
      "x": "bullying_rate",
      "y": "rate",
      "fill": "#3182bd",
      "r": 5,
      "tip": true,
      "channels": { "都道府県": "area_name" }
    }
  ],
  "xLabel": "小中学生100人あたりのいじめ認知件数（件）",
  "xGrid": true,
  "yLabel": "不登校の割合（%）",
  "yGrid": true
}
```

47都道府県の相関係数は-0.026で、ほぼ0です。認知件数は学校がいじめとして把握した件数なので、いじめの発生が多い県ほど不登校が多いかどうかは、この結果からは分かりません。100人あたりの認知件数が最も多い山形県（16.3件）の不登校の割合は3.17%で41位、最も少ない長崎県（2.4件）は3.63%で25位です。

## 教育委員会での使い方

- 自分の県の不登校の割合を全国や近隣の県と比較するときは、長期欠席の割合も並べて確認します。岡山県や奈良県のように長期欠席の順位のほうが大幅に高い県では、「病気」に分類された児童生徒の中に不登校と同じ支援が必要な人がいないかを、教育委員会が学校に確認する根拠になります
- スクールカウンセラーの配置を検討するときは、小学校と中学校を分けて推移を確認します。不登校の割合は中学校のほうが高い一方で、2012年度からの人数の増え方は小学校が6.1倍、中学校が2.4倍です。小学校への配置が今の人数に見合っているかを、教育委員会が見直す材料になります

## データの出典

本記事は e-Stat [社会・人口統計体系](https://www.e-stat.go.jp/statistics/00200502)の都道府県別教育データ（`education_by_prefecture_annual`）を 2026-12-30 時点で集計しています。元データは文部科学省の[児童生徒の問題行動・不登校等生徒指導上の諸課題に関する調査](https://www.mext.go.jp/a_menu/shotou/seitoshidou/1302902.htm)と[学校基本調査](https://www.mext.go.jp/b_menu/toukei/chousa01/kihon/1267995.htm)です。

Queriaは、社会・人口統計体系の列名・単位・文字コードを統一し、テーブルと列の説明をつけて公開しています。本記事で使った[都道府県別の教育データのテーブル](/datasets/queria/e_stat/social_demographic_statistics/education_by_prefecture_annual)から、自分の都道府県の不登校と長期欠席の割合を年度ごとに出し、全国や他の都道府県と比較できます。

```sql id=national
-- 全国の不登校の人数と割合。分母は小学校・中学校・義務教育学校・中等教育学校前期課程の在籍者数
-- 義務教育学校の在籍者数（E3905・E3906）は2019年度から収録されているので、2016〜2018年度の分母には入らない
-- 中等教育学校前期課程の不登校は2015年度から中学校の人数に入るので、分母にも2015年度から加える
WITH t AS (
  SELECT
    year,
    SUM(value) FILTER (item_code = 'E250802') AS absent_elem,
    SUM(value) FILTER (item_code = 'E350502') AS absent_middle,
    SUM(value) FILTER (item_code IN ('E2501', 'E3905')) AS students_elem,
    SUM(value) FILTER (item_code IN ('E3501', 'E3906') OR (item_code = 'E4805' AND year >= 2015)) AS students_middle
  FROM e_stat.social_demographic_statistics.education_by_prefecture_annual
  WHERE area_name = '全国' AND year BETWEEN 1991 AND 2023
    AND item_code IN ('E250802', 'E350502', 'E2501', 'E3905', 'E3501', 'E3906', 'E4805')
  GROUP BY year
)
SELECT
  year, absent_elem, absent_middle, absent_elem + absent_middle AS absent_total,
  students_elem, students_middle, students_elem + students_middle AS students_total,
  ROUND(absent_elem / students_elem * 100, 2) AS rate_elem,
  ROUND(absent_middle / students_middle * 100, 2) AS rate_middle,
  ROUND((absent_elem + absent_middle) / (students_elem + students_middle) * 100, 2) AS rate_total
FROM t
ORDER BY year
```

```sql id=national_long
SELECT year, '中学校' AS school, absent_middle AS absent, rate_middle AS rate FROM national
UNION ALL
SELECT year, '小学校' AS school, absent_elem AS absent, rate_elem AS rate FROM national
UNION ALL
SELECT year, '小中学校の合計' AS school, absent_total AS absent, rate_total AS rate FROM national
ORDER BY school, year
```

```sql id=pref
-- 2023年度の都道府県別の不登校・長期欠席。分母は national と同じ4種類の学校の在籍者数
WITH t AS (
  SELECT
    area_name,
    SUM(value) FILTER (item_code IN ('E250802', 'E350502')) AS absent,
    SUM(value) FILTER (item_code IN ('E250801', 'E350501')) AS illness,
    SUM(value) FILTER (item_code IN ('E2508', 'E3505')) AS long_absent,
    SUM(value) FILTER (item_code = 'E9502') AS bullying,
    SUM(value) FILTER (item_code IN ('E2501', 'E3501', 'E3905', 'E3906', 'E4805')) AS students
  FROM e_stat.social_demographic_statistics.education_by_prefecture_annual
  WHERE year = 2023 AND area_name != '全国'
  GROUP BY area_name
)
SELECT
  area_name, absent, students,
  absent / students * 100 AS rate_raw,
  ROUND(absent / students * 100, 2) AS rate,
  RANK() OVER (ORDER BY absent / students DESC) AS rate_rank,
  ROUND(long_absent / students * 100, 2) AS long_rate,
  RANK() OVER (ORDER BY long_absent / students DESC) AS long_rank,
  ROUND(illness / students * 100, 2) AS illness_rate,
  ROUND((long_absent - absent - illness) / students * 100, 2) AS other_rate,
  ROUND(absent / long_absent * 100, 1) AS absent_share,
  bullying / students * 100 AS bullying_raw,
  ROUND(bullying / students * 100, 1) AS bullying_rate,
  RANK() OVER (ORDER BY bullying / students DESC) AS bullying_rank
FROM t
ORDER BY rate_rank, area_name
```

```sql id=pref_rank
SELECT
  area_name, rate, absent, rate_rank,
  CASE WHEN rate_rank <= 10 THEN '上位10' WHEN rate_rank > 37 THEN '下位10' ELSE '中間' END AS grp
FROM pref
ORDER BY rate_raw DESC, area_name
```

```sql id=pref_reason
SELECT area_name, long_rate, '不登校' AS reason, rate AS value FROM pref
UNION ALL
SELECT area_name, long_rate, '病気' AS reason, illness_rate AS value FROM pref
UNION ALL
SELECT area_name, long_rate, '経済的理由・その他' AS reason, other_rate AS value FROM pref
ORDER BY long_rate DESC, area_name, reason
```

```sql id=rate_change
-- 2003年度と2023年度の不登校の割合の差（大きい15道県。差は表示する桁に丸めた割合どうしで計算し、並べ替えは丸める前の差で行う）
WITH base AS (
  SELECT
    area_name,
    SUM(value) FILTER (item_code IN ('E250802', 'E350502')) / SUM(value) FILTER (item_code IN ('E2501', 'E3501')) * 100 AS rate_2003
  FROM e_stat.social_demographic_statistics.education_by_prefecture_annual
  WHERE year = 2003 AND area_name != '全国'
  GROUP BY area_name
)
SELECT
  b.area_name,
  ROUND(b.rate_2003, 2) AS rate_2003,
  p.rate AS rate_2023,
  ROUND(p.rate - ROUND(b.rate_2003, 2), 2) AS rate_change,
  ROUND(p.rate_raw / b.rate_2003, 1) AS ratio
FROM base b
JOIN pref p ON p.area_name = b.area_name
ORDER BY p.rate_raw - b.rate_2003 DESC, b.area_name
LIMIT 15
```

```sql id=rate_change_long
SELECT area_name, '2003年度' AS part, rate_2003 AS value, rate_2023, 0 AS part_order FROM rate_change
UNION ALL
SELECT area_name, '2023年度までの増加' AS part, rate_change AS value, rate_2023, 1 AS part_order FROM rate_change
ORDER BY rate_2023 DESC, area_name, part_order
```

```sql id=correlations
-- 47都道府県の相関係数（図には使わない）
SELECT
  COUNT(*) AS prefectures,
  ROUND(CORR(bullying_raw, rate_raw), 3) AS corr_bullying,
  ROUND(CORR(long_rate - rate, rate_raw), 3) AS corr_other_long_absence
FROM pref
```
