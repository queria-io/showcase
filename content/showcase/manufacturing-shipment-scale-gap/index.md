---
format: 2
title: 製造品出荷額の都道府県ランキングは愛知県の59.3兆円が1位で、1事業所あたりでは山口県の38.1億円が1位
description: 2024年の都道府県別の製造品出荷額は愛知県の59.3兆円が最も多く、大阪府が静岡県を上回って2位です。1事業所あたりの出荷額では山口県の38.1億円が1位で、大阪府は39位（11.0億円）、東京都は45位（6.5億円）です。
ogDescription: 2024年の製造品出荷額は愛知県が59.3兆円で1位、大阪府が2位です。1事業所あたりでは山口県の38.1億円が1位で、大阪府は39位（11.0億円）です。
publishedAt: 2026-06-09
updatedAt: 2027-01-02
author:
  name: UD
  url: https://udus.dev
tags:
  - 製造業
  - 工業立地
  - 経済
datasets:
  - queria/e_stat
sources:
  - title: 統計でみる都道府県・市区町村のすがた（社会・人口統計体系）
    url: https://www.stat.go.jp/data/ssds/
    publisher: 総務省統計局
  - title: 経済構造実態調査
    url: https://www.stat.go.jp/data/kkj/index.html
    publisher: 総務省統計局
  - title: 社会・人口統計体系 項目定義（C 経済基盤）
    url: https://www.e-stat.go.jp/koumoku/koumoku_teigi/C
    publisher: 総務省統計局
  - title: 2025年経済構造実態調査 製造業事業所調査 結果の概要
    url: https://www.meti.go.jp/statistics/tyo/kkj/pdf/seizo_gaikyo2025.pdf
    publisher: 総務省・経済産業省
  - title: 2025年経済構造実態調査 製造業事業所調査 利用上の注意
    url: https://www.meti.go.jp/statistics/tyo/kkj/pdf/seizo_riyou2025.pdf
    publisher: 総務省・経済産業省
agentHint: 製造業従業者数(C3404)の2025年の値で2024年の製造品出荷額等(C3401)を割り、従業者1人あたりの出荷額を都道府県別に出して。1事業所あたりの出荷額の順位とどれだけ違うかを比べて
socialAnnounce: |-
  2024年の製造品出荷額を都道府県別に集計しました。1位は愛知県の59.3兆円、2位は大阪府、3位は静岡県です。事業所数で割った1事業所あたりの出荷額では、山口県の38.1億円が1位、大阪府は39位です。

  製造業向けの営業エリアや、工場立地の検討に。
---

2024年の製造品出荷額は愛知県の59.3兆円が最も多く、2位の大阪府の約3.0倍です。2023年に3位だった大阪府は、静岡県を上回って2位になりました。出荷額を事業所数で割った1事業所あたりの出荷額では、山口県の38.1億円が1位で、大分県（35.4億円）、三重県（34.7億円）が続きます。大阪府は1事業所あたりでは39位（11.0億円）、出荷額16位の東京都は45位（6.5億円）です。

製造業向けに設備・資材・物流・保守といったサービスを提供する企業は、工場が多い地域をもとに営業エリアや拠点の配置を決めます。工場の数が多い地域と、1つひとつの工場が大きい地域は一致するとは限りません。少数の大規模なプラントが集まる地域と、中小の事業所が数多く集まる地域とでは、営業の進め方も提案する商材も変わります。

この記事では、e-Statの[社会・人口統計体系](https://www.stat.go.jp/data/ssds/)に収録された都道府県別の製造業データを使い、製造品出荷額と、1事業所あたりの出荷額の2つの指標で、工業の地域差を比較します。

## 製造品出荷額は愛知県の59.3兆円が最も多く、大阪府の約3.0倍

この統計の製造業のデータは、[経済構造実態調査](https://www.stat.go.jp/data/kkj/index.html)（製造業）などを出典としており、都道府県別に次の指標が収録されています。

| コード | 指標           | 単位   |
| ------ | -------------- | ------ |
| C3401  | 製造品出荷額等 | 百万円 |
| C3403  | 製造業事業所数 | 事業所 |
| C3404  | 製造業従業者数 | 人     |

製造品出荷額等（`C3401`）は2024年の1年間の合計、事業所数（`C3403`）と従業者数（`C3404`）は2025年6月1日時点の値を使います。どちらも2025年に実施された経済構造実態調査の製造業事業所調査の結果です。個人経営を除くすべての製造業事業所の値で、産業分類ごとに出荷額の上位9割を占める事業所の報告をもとに、全体を推計しています（[利用上の注意](https://www.meti.go.jp/statistics/tyo/kkj/pdf/seizo_riyou2025.pdf)）。この出荷額を事業所数で割って「1事業所あたり出荷額」を求めます。まず、47都道府県の製造品出荷額の順位です。

```spec
{
  "plot": [
    {
      "mark": "barX",
      "data": {
        "from": "total_top"
      },
      "x": "shipment",
      "y": "area_name",
      "sort": {
        "y": "data"
      },
      "fill": {
        "sql": "'上位10'"
      },
      "tip": true
    },
    {
      "mark": "barX",
      "data": {
        "from": "total_mid"
      },
      "x": "shipment",
      "y": "area_name",
      "sort": {
        "y": "data"
      },
      "fill": {
        "sql": "'中間'"
      },
      "tip": true
    },
    {
      "mark": "barX",
      "data": {
        "from": "total_bottom"
      },
      "x": "shipment",
      "y": "area_name",
      "sort": {
        "y": "data"
      },
      "fill": {
        "sql": "'下位10'"
      },
      "tip": true
    },
    {
      "legend": "color"
    }
  ],
  "colorDomain": [
    "上位10",
    "中間",
    "下位10"
  ],
  "colorRange": [
    "#3b82f6",
    "#93c5fd",
    "#94a3b8"
  ],
  "colorLabel": null,
  "xLabel": "製造品出荷額等（兆円）",
  "xGrid": true,
  "xZero": true,
  "yLabel": "都道府県",
  "height": 980
}
```

1位の愛知県（59.3兆円）は、2位の大阪府（19.80兆円）の約3.0倍です。愛知県の出荷額は、輸送用機械が最も多くを占めます（[結果の概要](https://www.meti.go.jp/statistics/tyo/kkj/pdf/seizo_gaikyo2025.pdf)の第6表）。3位は静岡県（19.77兆円）、4位は兵庫県（19.49兆円）、5位は神奈川県（18.71兆円）です。最も少ないのは沖縄県（0.52兆円）で、高知県（0.65兆円）、鳥取県（0.92兆円）が続きます。愛知県の出荷額は沖縄県の約115倍です。

47都道府県の出荷額、2023年の順位、2023年からの増減率、1事業所あたりの出荷額は次の表のとおりです。

```spec
{ "input": "table", "from": "rank_table" }
```

## 大阪府が静岡県を上回り、2位と3位が入れ替わった

大阪府の出荷額は2023年から2.4%増え、静岡県はほぼ横ばい（0.0%）でした。2つの府県の差は0.03兆円です。2024年の値は、2023年の値より新しい事業所の名簿をもとに集計されているため、順位や増減には名簿の違いによる分も含まれます（[利用上の注意](https://www.meti.go.jp/statistics/tyo/kkj/pdf/seizo_riyou2025.pdf)）。この記事の2023年の値は2025年8月の公表値で、新しい名簿を反映して再集計された参考値ではありません。

兵庫県は5.6%増えて神奈川県を上回り、5位から4位になりました。

増加率が最も高いのは長崎県の27.1%で、順位は40位から38位に上がりました。減少率が最も高いのは和歌山県の13.6%で、33位から35位に下がっています。

## 1事業所あたりの出荷額は、山口県が38.1億円で1位

製造品出荷額を事業所数で割ると、順位は次のように変わります。

```spec
{
  "plot": [
    {
      "mark": "barX",
      "data": {
        "from": "pe_top"
      },
      "x": "per_estab",
      "y": "area_name",
      "sort": {
        "y": "data"
      },
      "fill": {
        "sql": "'上位10'"
      },
      "tip": true
    },
    {
      "mark": "barX",
      "data": {
        "from": "pe_mid"
      },
      "x": "per_estab",
      "y": "area_name",
      "sort": {
        "y": "data"
      },
      "fill": {
        "sql": "'中間'"
      },
      "tip": true
    },
    {
      "mark": "barX",
      "data": {
        "from": "pe_bottom"
      },
      "x": "per_estab",
      "y": "area_name",
      "sort": {
        "y": "data"
      },
      "fill": {
        "sql": "'下位10'"
      },
      "tip": true
    },
    {
      "legend": "color"
    }
  ],
  "colorDomain": [
    "上位10",
    "中間",
    "下位10"
  ],
  "colorRange": [
    "#22c55e",
    "#86efac",
    "#94a3b8"
  ],
  "colorLabel": null,
  "xLabel": "一事業所あたり出荷額（億円）",
  "xGrid": true,
  "xZero": true,
  "yLabel": "都道府県",
  "height": 980
}
```

1事業所あたり出荷額の1位は山口県（38.1億円）で、大分県（35.4億円）、三重県（34.7億円）が続きます。出荷額が最も多い産業は、山口県が化学、大分県が非鉄金属、三重県が輸送用機械です（[結果の概要](https://www.meti.go.jp/statistics/tyo/kkj/pdf/seizo_gaikyo2025.pdf)の第6表）。山口県の事業所数は1,927で大阪府の約9分の1ですが、1事業所あたりの従業者数は50.1人で、大阪府（24.4人）の約2倍です。出荷額の総額では18位の山口県が、1事業所あたりでは1位です。

出荷額2位の大阪府は1事業所あたりでは39位（11.0億円）、出荷額16位の東京都は45位（6.5億円）です。1事業所あたりの従業者数は大阪府が24.4人、東京都が17.7人で、山口県（50.1人）の半分以下です。46位は高知県（6.1億円）、47位は沖縄県（5.4億円）で、山口県は沖縄県の約7.1倍です。出荷額1位の愛知県は、1事業所あたりでも4位（33.5億円）です。

この指標は総額を事業所数で割った平均値です。少数の大規模プラントが出荷額の大半を占める県では、県内の事業所の多くを占める中小事業所の規模より大きな値になります。

## 全国の製造品出荷額は2024年に約382兆円で1975年以降の最高になり、事業所数は1991年の約半分

全国の製造品出荷額の推移を1975年から並べました。

```spec
{
  "plot": [
    {
      "mark": "line",
      "data": {
        "from": "national_trend"
      },
      "x": "year",
      "y": "shipment",
      "stroke": "#ef4444",
      "tip": true
    },
    {
      "mark": "dot",
      "data": {
        "from": "national_trend"
      },
      "x": "year",
      "y": "shipment",
      "tip": true,
      "fill": "#ef4444"
    },
    {
      "mark": "ruleX",
      "data": [
        {}
      ],
      "x": 2008,
      "stroke": "#64748b",
      "strokeDasharray": "6,4"
    },
    {
      "mark": "text",
      "data": [
        {
          "text_value": "リーマンショック"
        }
      ],
      "x": 2008,
      "fill": "#64748b",
      "text": "text_value",
      "fontSize": 11,
      "textAnchor": "middle"
    }
  ],
  "xLabel": "年",
  "xTickFormat": "d",
  "yLabel": "製造品出荷額等（兆円）",
  "yGrid": true
}
```

全国の製造品出荷額は、1991年の約341兆円が2019年までの最高で、その後は2002年の約269兆円まで減り、2007年に約337兆円まで戻りました。世界金融危機（リーマンショック）では、2008年の約336兆円から2009年の約265兆円へ、1年で約2割減っています。その後は増減しながら回復し、調査が替わった2020年は約302兆円に減ったものの、2022年には約362兆円と1991年を上回りました。2024年は約382兆円で、1975年以降で最も多い金額です。

1991年と2024年では、出荷している事業所の数が違います。1991年は430,414事業所・1,135万人、2024年分を調べた2025年6月時点は214,719事業所・761万人で、事業所数は約半分、従業者数は約3分の2です。約半分の事業所が、名目で約12%多い金額を出荷しています。

事業所数は、集計の範囲が変わる前から減っています。2019年までの工業統計は従業者4人以上の事業所だけを集計しており、この範囲では1991年の430,414から2019年の185,116まで57%減りました。今の経済構造実態調査は3人以下の事業所も含むため、2022年の事業所数は前年より26%多くなっています（従業者数は3.3%増）。[項目定義](https://www.e-stat.go.jp/koumoku/koumoku_teigi/C)にも、調査対象が異なるため時系列比較には十分な留意が必要と書かれています。今の調査は3人以下の事業所を含む一方、個人経営の事業所を除いています。集計の範囲が違うため、1991年と比較した「約半分」は目安です。

金額は名目値なので、近年の増加には原材料価格の上昇や円安による増加分も含まれると考えられます。

## 営業・立地戦略への活用

このデータは、製造業を顧客とする事業や工場立地の検討に次のように使えます。

- 必要な取引先数の見積もり: 取引先1件あたりの自社の売上が、取引先の出荷額に比例すると仮定します。山口県（38.1億円）で大阪府（11.0億円）と同じ売上を得るのに必要な取引先の数は、大阪府の3割弱です。平均どうしの比なので、訪問先のリストを作る前に、その値が少数の大規模プラントによるものか、県全体の事業所が大きいためかを、企業情報や工業団地の立地で確認します
- 営業体制: 1事業所あたりが大きい県（山口・大分・三重など）は大口の取引先を担当者が継続して訪問する営業、小さい県（大阪・東京など）は多数の取引先に対応する代理店や販路を使う営業と、人員の配置を変えます
- 撤退ラインの設定: 総額と1事業所あたりがどちらも下位の県は、大口・小口のどちらの取引先も少ないと考えられます。専任の担当者を置かずに広域の担当者が受け持つかどうかの判断に使えます

## データの出典

本記事は e-Stat [社会・人口統計体系](https://www.stat.go.jp/data/ssds/)の都道府県別経済データ（`economic_base_by_prefecture_annual`）を2027年1月2日時点で集計しています。元の統計は、2019年までが工業統計（2011年と2015年は経済センサス-活動調査）、2020年以降が[経済構造実態調査](https://www.stat.go.jp/data/kkj/index.html)と経済センサス-活動調査です。2024年の全国と47都道府県の出荷額は、[2025年経済構造実態調査の結果の概要](https://www.meti.go.jp/statistics/tyo/kkj/pdf/seizo_gaikyo2025.pdf)の値と一致します。

Queriaは、e-Statなどの行政のオープンデータを、列名・単位・文字コードを統一し、テーブルや列の意味をメタデータとして付けて公開しています。本記事で使った[製造業を含む経済基盤テーブル](/datasets/queria/e_stat/social_demographic_statistics/economic_base_by_prefecture_annual)から、自社の営業エリアにあたる都道府県の出荷額や1事業所あたりの出荷額を確認できます。

```sql id=total_top
WITH s AS (SELECT area_name, MAX(TRY_CAST(value AS DOUBLE)) v FROM e_stat.social_demographic_statistics.economic_base_by_prefecture_annual WHERE item_code = 'C3401' AND year = 2024 AND area_name != '全国' AND TRY_CAST(value AS DOUBLE) IS NOT NULL GROUP BY area_name), ranked AS (SELECT area_name, ROUND(v / 1000000, 2) AS shipment, ROW_NUMBER() OVER (ORDER BY v DESC, area_name) AS rn FROM s) SELECT area_name, shipment FROM ranked WHERE rn <= 10 ORDER BY rn
```

```sql id=total_mid
WITH s AS (SELECT area_name, MAX(TRY_CAST(value AS DOUBLE)) v FROM e_stat.social_demographic_statistics.economic_base_by_prefecture_annual WHERE item_code = 'C3401' AND year = 2024 AND area_name != '全国' AND TRY_CAST(value AS DOUBLE) IS NOT NULL GROUP BY area_name), ranked AS (SELECT area_name, ROUND(v / 1000000, 2) AS shipment, ROW_NUMBER() OVER (ORDER BY v DESC, area_name) AS rn FROM s) SELECT area_name, shipment FROM ranked WHERE rn > 10 AND rn <= 37 ORDER BY rn
```

```sql id=total_bottom
WITH s AS (SELECT area_name, MAX(TRY_CAST(value AS DOUBLE)) v FROM e_stat.social_demographic_statistics.economic_base_by_prefecture_annual WHERE item_code = 'C3401' AND year = 2024 AND area_name != '全国' AND TRY_CAST(value AS DOUBLE) IS NOT NULL GROUP BY area_name), ranked AS (SELECT area_name, ROUND(v / 1000000, 2) AS shipment, ROW_NUMBER() OVER (ORDER BY v DESC, area_name) AS rn FROM s) SELECT area_name, shipment FROM ranked WHERE rn > 37 ORDER BY rn
```

```sql id=pe_top
WITH s AS (SELECT area_name, MAX(TRY_CAST(value AS DOUBLE)) v FROM e_stat.social_demographic_statistics.economic_base_by_prefecture_annual WHERE item_code = 'C3401' AND year = 2024 AND area_name != '全国' AND TRY_CAST(value AS DOUBLE) IS NOT NULL GROUP BY area_name), n AS (SELECT area_name, MAX(TRY_CAST(value AS DOUBLE)) v FROM e_stat.social_demographic_statistics.economic_base_by_prefecture_annual WHERE item_code = 'C3403' AND year = 2025 AND area_name != '全国' AND TRY_CAST(value AS DOUBLE) IS NOT NULL GROUP BY area_name), ranked AS (SELECT s.area_name, ROUND(s.v / n.v / 100, 1) AS per_estab, ROW_NUMBER() OVER (ORDER BY s.v / n.v DESC, s.area_name) AS rn FROM s JOIN n ON s.area_name = n.area_name) SELECT area_name, per_estab FROM ranked WHERE rn <= 10 ORDER BY rn
```

```sql id=pe_mid
WITH s AS (SELECT area_name, MAX(TRY_CAST(value AS DOUBLE)) v FROM e_stat.social_demographic_statistics.economic_base_by_prefecture_annual WHERE item_code = 'C3401' AND year = 2024 AND area_name != '全国' AND TRY_CAST(value AS DOUBLE) IS NOT NULL GROUP BY area_name), n AS (SELECT area_name, MAX(TRY_CAST(value AS DOUBLE)) v FROM e_stat.social_demographic_statistics.economic_base_by_prefecture_annual WHERE item_code = 'C3403' AND year = 2025 AND area_name != '全国' AND TRY_CAST(value AS DOUBLE) IS NOT NULL GROUP BY area_name), ranked AS (SELECT s.area_name, ROUND(s.v / n.v / 100, 1) AS per_estab, ROW_NUMBER() OVER (ORDER BY s.v / n.v DESC, s.area_name) AS rn FROM s JOIN n ON s.area_name = n.area_name) SELECT area_name, per_estab FROM ranked WHERE rn > 10 AND rn <= 37 ORDER BY rn
```

```sql id=pe_bottom
WITH s AS (SELECT area_name, MAX(TRY_CAST(value AS DOUBLE)) v FROM e_stat.social_demographic_statistics.economic_base_by_prefecture_annual WHERE item_code = 'C3401' AND year = 2024 AND area_name != '全国' AND TRY_CAST(value AS DOUBLE) IS NOT NULL GROUP BY area_name), n AS (SELECT area_name, MAX(TRY_CAST(value AS DOUBLE)) v FROM e_stat.social_demographic_statistics.economic_base_by_prefecture_annual WHERE item_code = 'C3403' AND year = 2025 AND area_name != '全国' AND TRY_CAST(value AS DOUBLE) IS NOT NULL GROUP BY area_name), ranked AS (SELECT s.area_name, ROUND(s.v / n.v / 100, 1) AS per_estab, ROW_NUMBER() OVER (ORDER BY s.v / n.v DESC, s.area_name) AS rn FROM s JOIN n ON s.area_name = n.area_name) SELECT area_name, per_estab FROM ranked WHERE rn > 37 ORDER BY rn
```

```sql id=national_trend
SELECT s.year, s.shipment, n.estab, n.workers FROM (SELECT year, ROUND(MAX(TRY_CAST(value AS DOUBLE)) / 1000000, 1) AS shipment FROM e_stat.social_demographic_statistics.economic_base_by_prefecture_annual WHERE item_code = 'C3401' AND area_name = '全国' AND TRY_CAST(value AS DOUBLE) IS NOT NULL AND year <= 2024 GROUP BY year) s LEFT JOIN (SELECT year, ROUND(MAX(CASE WHEN item_code = 'C3403' THEN TRY_CAST(value AS DOUBLE) END)) AS estab, ROUND(MAX(CASE WHEN item_code = 'C3404' THEN TRY_CAST(value AS DOUBLE) END)) AS workers FROM e_stat.social_demographic_statistics.economic_base_by_prefecture_annual WHERE area_name = '全国' AND item_code IN ('C3403', 'C3404') GROUP BY year) n ON s.year = n.year ORDER BY s.year
```

```sql id=rank_table
WITH p AS (SELECT area_name, MAX(TRY_CAST(value AS DOUBLE)) FILTER (WHERE item_code = 'C3401' AND year = 2024) AS s, MAX(TRY_CAST(value AS DOUBLE)) FILTER (WHERE item_code = 'C3401' AND year = 2023) AS s_prev, MAX(TRY_CAST(value AS DOUBLE)) FILTER (WHERE item_code = 'C3403' AND year = 2025) AS n, MAX(TRY_CAST(value AS DOUBLE)) FILTER (WHERE item_code = 'C3404' AND year = 2025) AS w FROM e_stat.social_demographic_statistics.economic_base_by_prefecture_annual WHERE item_code IN ('C3401', 'C3403', 'C3404') AND year BETWEEN 2023 AND 2025 AND area_name != '全国' GROUP BY area_name) SELECT CAST(RANK() OVER (ORDER BY s DESC) AS INTEGER) AS "順位", area_name AS "都道府県", ROUND(s / 1000000, 2) AS "出荷額（兆円）", CAST(RANK() OVER (ORDER BY s_prev DESC) AS INTEGER) AS "2023年の順位", ROUND((s / s_prev - 1) * 100, 1) + 0 AS "増減率（%）", ROUND(s / n / 100, 1) AS "1事業所あたり（億円）", CAST(RANK() OVER (ORDER BY s / n DESC) AS INTEGER) AS "1事業所あたりの順位", CAST(n AS INTEGER) AS "事業所数", ROUND(w / n, 1) AS "1事業所あたり従業者数（人）" FROM p ORDER BY s DESC
```

```sql id=national_scale
-- 図にはしない。本文の全国の事業所数・従業者数の裏付け
SELECT year, MAX(CASE WHEN item_code = 'C3403' THEN TRY_CAST(value AS DOUBLE) END) AS estab, MAX(CASE WHEN item_code = 'C3404' THEN TRY_CAST(value AS DOUBLE) END) AS workers FROM e_stat.social_demographic_statistics.economic_base_by_prefecture_annual WHERE area_name = '全国' AND item_code IN ('C3403', 'C3404') AND year IN (1991, 2019, 2021, 2022, 2025) GROUP BY year ORDER BY year
```
