---
format: 2
title: 製造業に100円の需要が生まれたとき国内で増える付加価値は、1995年の89.8円から2020年は77.5円に下がりました
description: 産業連関表の13部門で、製造業の需要100円が国内の付加価値になる額は1995年の89.8円から2011年に74.3円まで下がり、2020年は77.5円でした。不動産は98.1円、商業は95.9円です。
ogDescription: 産業連関表で、需要100円のうち国内の付加価値になる額を産業別・年別に比較しました。
publishedAt: 2026-12-17
author:
  name: UD
  url: https://udus.dev
tags:
  - 産業連関表
  - 経済波及効果
  - 製造業
datasets:
  - queria/io_tables
sources:
  - title: 産業連関表
    url: https://www.soumu.go.jp/toukei_toukatsu/data/io/index.htm
    publisher: 総務省
agentHint: 2020年の統合小分類（188部門）で、製造業のうち国内の付加価値誘発が低い部門を並べて、輸入係数との関係を調べて
socialAnnounce: |-
  需要100円が国内の付加価値になる額を産業別に比較しました。

  製造業は1995年の89.8円から2020年は77.5円に下がりました。
  誘致する産業を選ぶ自治体の担当者に。Queriaは行政のオープンデータを整えて公開しています。
---

製造業に100円の需要が生まれたとき、国内で増える付加価値は2020年に77.5円です。1995年は89.8円で、2011年の74.3円まで下がったあと、2020年までに3.2円上がりました。不動産は同じ条件で98.1円、商業は95.9円です。

使ったのは総務省ほか各府省がまとめる[産業連関表](https://www.soumu.go.jp/toukei_toukatsu/data/io/index.htm)です。産業どうしの取引を表にしたものです。付加価値は、国内の産業が生み出す所得や利益の合計です。ある産業の製品に最終的な需要が1単位生まれたとき、国内のすべての産業でどれだけ付加価値が増えるかを「付加価値誘発係数」として計算できます。この記事ではこの値を100倍して、100円あたりの円で書きます。ここでの需要は、国内で生産した製品への需要です。輸入品への需要は含みません。係数は全国の取引から計算した値で、都道府県や市区町村の内側に残る額ではありません。

## 製造業の付加価値は1995年の89.8円から2011年に74.3円まで下がり、2020年は77.5円になりました

この記事で使う産業連関表は1995年・2005年・2011年・2015年・2020年の5時点です。13部門の分類は年ごとに部門名が少し違いますが、下の6部門は5時点とも同じ名前で載っています。下の図は、そのうち6部門で、需要100円あたりの国内の付加価値を並べたものです。13部門表と37部門表では部門の範囲が違うため、同じ部門でも値が少し異なります（2020年の商業は13部門表で95.9円、37部門表で95.7円）。

```sql id=va_by_year
SELECT t.year AS year, TRIM(m.name) AS sector, ROUND(100 * m.value_added_multiplier, 1) AS va
FROM io_tables.japan.multipliers_by_sector m
JOIN io_tables.japan.tables t USING (table_id)
WHERE m.table_id IN ('national_1995_13', 'national_2005_13', 'national_2011_13', 'national_2015_13', 'national_2020_13')
  AND TRIM(m.name) IN ('製造業', '建設', '商業', '不動産', '公務', '金融・保険')
```

```spec title="需要100円あたりの国内の付加価値（13部門）"
{
  "plot": [
    {
      "mark": "line",
      "data": { "from": "va_by_year" },
      "x": "year",
      "y": "va",
      "stroke": "sector",
      "tip": true
    },
    {
      "mark": "dot",
      "data": { "from": "va_by_year" },
      "x": "year",
      "y": "va",
      "fill": "sector",
      "tip": true
    },
    { "legend": "color" }
  ],
  "xTickFormat": "d",
  "xLabel": "産業連関表の年",
  "yLabel": "国内の付加価値（円）",
  "colorLabel": null
}
```

1995年は製造業以外の5部門が92円以上で、製造業は89.8円と6部門で最も低い値でした。2005年に79.9円、2011年に74.3円と製造業は15.4円下がり、建設は6.3円（92.6円から86.3円）、商業は2.4円（97.9円から95.6円）、不動産は1.1円（99.2円から98.1円）の低下でした。製造業の低下幅は、ほかの5部門の2倍以上あります。2011年から2020年にかけて製造業は3.2円上がり、建設は0.4円、商業は0.3円上がりました。

製造業の輸入係数（国内の需要に占める輸入の割合）は、1995年の8.8%から2005年に14.9%、2011年に17.1%、2020年に21.5%と上がっています。2011年までは、輸入係数が上がった時期に付加価値が下がっています。2011年から2020年は、輸入係数が4.4ポイント上がり、付加価値も3.2円上がりました。

```sql id=mfg_import
-- プロットはしない。本文の輸入係数の裏付け
SELECT t.year AS year, ROUND(100 * m.import_coefficient, 1) AS import_pct
FROM io_tables.japan.multipliers_by_sector m
JOIN io_tables.japan.tables t USING (table_id)
WHERE m.table_id IN ('national_1995_13', 'national_2005_13', 'national_2011_13', 'national_2015_13', 'national_2020_13')
  AND TRIM(m.name) = '製造業'
ORDER BY year
```

## 2020年の37部門では、製造業の19部門がすべて90円を下回りました

13部門の「製造業」は、中に19の部門を含みます。2020年の37部門表で、需要100円あたりの国内の付加価値を並べると、低い順に石油・石炭製品の48.7円、非鉄金属の49.3円、電気・ガス・熱供給の72.4円、情報通信機器の73.5円と続きます。

```sql id=sector37
SELECT TRIM(name) AS sector,
       ROUND(100 * value_added_multiplier, 1) AS va,
       CASE WHEN TRIM(name) IN ('飲食料品', '繊維製品', 'パルプ・紙・木製品', '化学製品', '石油・石炭製品', 'プラスチック・ゴム製品', '窯業・土石製品', '鉄鋼', '非鉄金属', '金属製品', 'はん用機械', '生産用機械', '業務用機械', '電子部品', '電気機械', '情報通信機器', '輸送機械', 'その他の製造工業製品', '事務用品')
            THEN '製造業の部門' ELSE 'それ以外' END AS grp
FROM io_tables.japan.multipliers_by_sector
WHERE table_id = 'national_2020_37'
```

```sql id=sector37_count
-- プロットはしない。本文の部門数の裏付け
SELECT grp, COUNT(*) AS sectors, COUNT(*) FILTER (WHERE va < 90) AS below_90, MAX(va) AS max_va
FROM sector37
GROUP BY grp
```

```spec title="需要100円あたりの国内の付加価値（2020年、37部門）"
{
  "plot": [
    {
      "mark": "barX",
      "data": { "from": "sector37" },
      "x": "va",
      "y": "sector",
      "fill": "grp",
      "sort": { "y": "x" },
      "tip": true
    },
    { "legend": "color" }
  ],
  "height": 760,
  "marginLeft": 150,
  "xLabel": "国内の付加価値（円）",
  "yLabel": null,
  "colorLabel": null,
  "colorDomain": ["製造業の部門", "それ以外"],
  "colorRange": ["#7c3aed", "#94a3b8"]
}
```

37部門のうち90円を下回るのは24部門で、製造業の19部門はすべてそこに入ります。製造業の部門で最も高いのはその他の製造工業製品の88.0円です。製造業以外で90円を下回るのは、電気・ガス・熱供給の72.4円、農林漁業の86.7円、建設の89.1円、運輸・郵便の89.6円、医療・福祉の89.6円の5部門です。不動産は98.1円、商業は95.7円です。

## 製造業は生産誘発係数が13部門で最大なのに、国内の付加価値は2番目に低くなっています

経済波及効果の試算では、最終需要が国内の生産を何倍に増やすかを示す「生産誘発係数」がよく使われます。13部門の2020年では、製造業が1.93倍で最大です。国内の付加価値は77.5円で、13部門の中で2番目に低い値です。最も低いのは電気・ガス・水道の76.2円です。

```sql id=sector13
SELECT TRIM(name) AS '部門',
       ROUND(output_multiplier, 2) AS '生産誘発係数（倍）',
       ROUND(100 * value_added_multiplier, 1) AS '国内の付加価値（円）',
       ROUND(100 * import_coefficient, 1) AS '輸入係数（%）'
FROM io_tables.japan.multipliers_by_sector
WHERE table_id = 'national_2020_13'
ORDER BY output_multiplier DESC
```

```spec
{
  "input": "table",
  "from": "sector13"
}
```

生産誘発係数が高い製造業・農林漁業・建設は、国内の生産額を大きく増やします。生産額には、原材料など他の産業から買う分（中間投入）が含まれるので、国内の所得や利益になる付加価値とは別の値です。製造業は生産誘発係数が1.93倍でも、国内の付加価値は77.5円です。不動産は生産誘発係数が1.28倍で13部門の最低ですが、国内の付加価値は98.1円で最高です。

## 2011年から2020年に、輸送機械は2.4円、非鉄金属は7.5円下がり、鉄鋼は7.3円、石油・石炭製品は19.0円上がりました

13部門の製造業は、2011年から2020年にかけて3.2円上がっています。37部門の製造業の部門ごとに見ると、部門ごとに上下の向きが異なります。2011年と2020年の両方に同じ名前で載っている17部門を比較しました（情報通信機器とプラスチック・ゴム製品は2011年の表の部門名が異なるため除いています）。

```sql id=mfg_change
WITH a AS (
  SELECT TRIM(name) AS sector, 100 * value_added_multiplier AS v FROM io_tables.japan.multipliers_by_sector WHERE table_id = 'national_2011_37'
), b AS (
  SELECT TRIM(name) AS sector, 100 * value_added_multiplier AS v FROM io_tables.japan.multipliers_by_sector WHERE table_id = 'national_2020_37'
)
SELECT a.sector, ROUND(a.v, 1) AS v2011, ROUND(b.v, 1) AS v2020, ROUND(b.v - a.v, 1) AS diff
FROM a JOIN b USING (sector)
WHERE a.sector IN ('飲食料品', '繊維製品', 'パルプ・紙・木製品', '化学製品', '石油・石炭製品', '窯業・土石製品', '鉄鋼', '非鉄金属', '金属製品', 'はん用機械', '生産用機械', '業務用機械', '電子部品', '電気機械', '輸送機械', 'その他の製造工業製品', '事務用品')
ORDER BY diff
```

```sql id=mfg_change_count
-- プロットはしない。本文の部門数の裏付け
SELECT COUNT(*) AS sectors, COUNT(*) FILTER (WHERE diff > 0) AS up, COUNT(*) FILTER (WHERE diff < 0) AS down
FROM mfg_change
```

```spec title="製造業の17部門の国内の付加価値（灰色が2011年、紫が2020年）"
{
  "plot": [
    {
      "mark": "ruleY",
      "data": { "from": "mfg_change" },
      "y": "sector",
      "x1": "v2011",
      "x2": "v2020",
      "sort": { "y": "data" },
      "stroke": "#cbd5e1",
      "strokeWidth": 3
    },
    {
      "mark": "dot",
      "data": { "from": "mfg_change" },
      "x": "v2011",
      "y": "sector",
      "sort": { "y": "data" },
      "fill": "#94a3b8",
      "r": 4.4,
      "tip": true
    },
    {
      "mark": "dot",
      "data": { "from": "mfg_change" },
      "x": "v2020",
      "y": "sector",
      "sort": { "y": "data" },
      "fill": "#7c3aed",
      "r": 5.4,
      "tip": true
    }
  ],
  "height": 560,
  "marginLeft": 150,
  "xLabel": "国内の付加価値（円）",
  "yLabel": null
}
```

17部門のうち上がったのは12部門、下がったのは5部門です。最も大きく下がったのは非鉄金属の7.5円（56.8円から49.3円）で、輸送機械は2.4円（78.3円から75.9円）、電気機械は1.9円（78.2円から76.3円）、電子部品は1.4円下がりました。上がった部門では石油・石炭製品が19.0円（29.8円から48.7円）、鉄鋼が7.3円（68.0円から75.3円）、金属製品が4.9円、窯業・土石製品が4.3円、化学製品が4.0円です。下がった5部門は、非鉄金属・輸送機械・電気機械・電子部品・業務用機械です。石油・石炭製品の19.0円のように変化が大きい部門は、2011年と2020年の表で部門の中身や価格が違う影響を含む可能性があります。

## 誘致する産業を決める前に、生産誘発係数と付加価値を比較します

産業振興担当の自治体職員が工場の誘致や設備投資の経済波及効果を試算するとき、投資額に生産誘発係数を掛ければ国内の生産の増加額が出ます。同じ100円でも、製造業は国内の付加価値が77.5円、商業は95.9円、不動産は98.1円です。生産誘発係数は製造業が1.93倍で最大なので、生産額だけで産業を選ぶと、国内の付加価値が小さい産業を選びやすくなります。係数は全国の取引から計算した値なので、自治体の内側に残る額は、この値より小さくなります。

- 誘致する産業の候補ごとに、生産誘発係数と国内の付加価値を比較します。
- 試算には2020年表の係数を使います。製造業の付加価値は1995年の89.8円から2011年までに15.4円下がっており、1995年の係数では国内の付加価値を多く見積もります。
- 候補の産業が決まったら、13部門ではなく37部門以上の分類で、国内の付加価値の水準を確認します。製造業の中でも、石油・石炭製品と非鉄金属は50円を下回り、生産用機械・金属製品・その他の製造工業製品は86円以上です。

## データの出典

本記事は総務省ほかが公表する[産業連関表](https://www.soumu.go.jp/toukei_toukatsu/data/io/index.htm)を、Queria の `io_tables` データセットの[部門別の誘発係数のテーブル](/datasets/queria/io_tables/japan/multipliers_by_sector)で、2026年12月17日時点で集計しています。

産業連関表は年ごと・分類ごとに部門の分け方が違い、そのままでは年をまたいで比較できません。Queriaは各表の部門名と係数を同じ形式で公開しているので、誘致する産業の候補ごとに、年ごとの付加価値を[部門別の誘発係数のテーブル](/datasets/queria/io_tables/japan/multipliers_by_sector)から確認できます。係数の整理に時間を取られず、産業を選ぶ判断に使えます。
