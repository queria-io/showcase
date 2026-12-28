---
format: 2
title: サービス産業の活動量は2019年を上回ったが、金融業・保険業は39.1%増え、卸売業は21.7%減った
description: 第3次産業活動指数の直近12か月（2025年11月〜2026年10月）は2019年平均を2.0ポイント上回りました。業種別では金融業・保険業が39.1%増、卸売業は21.7%減で、13業種のうち2019年を上回るのは5業種です。
publishedAt: 2026-07-21
updatedAt: 2026-12-28
author:
  name: UD
  url: https://udus.dev
tags:
  - 経済産業省
  - サービス産業
  - 景気指標
datasets:
  - queria/meti
sources:
  - title: 第3次産業活動指数
    url: https://www.meti.go.jp/statistics/tyo/sanzi/index.html
    publisher: 経済産業省
  - title: 第3次産業活動指数の概要
    url: https://www.meti.go.jp/statistics/tyo/sanzi/gaiyo.html
    publisher: 経済産業省
  - title: 第3次産業活動指数 2020年基準改定の概要
    url: https://www.meti.go.jp/statistics/tyo/sanzi/result/pdf/b2020_ITA_ovvj.pdf
    publisher: 経済産業省
agentHint: 宿泊業・飲食サービス業の季節調整済指数を2018年以降の月次で出して。底がいつで直近どこまで戻ったかを、下がり続ける卸売業と並べて
socialAnnounce: |-
  経済産業省の第3次産業活動指数の106か月分を集計しました。

  直近12か月の活動量は、サービス産業全体では2019年平均を2.0ポイント上回りました。業種別では金融業・保険業が39.1%増、卸売業が21.7%減でした。
  Queriaは行政のオープンデータを整えて公開しています。
---

経済産業省の[第3次産業活動指数](https://www.meti.go.jp/statistics/tyo/sanzi/index.html)で、サービス産業全体の直近12か月（2025年11月〜2026年10月）の活動量は、2019年平均を2.0ポイント上回りました。13業種のうち2019年を上回っているのは5業種で、金融業・保険業は39.1%増、情報通信業は17.6%増です。卸売業・小売業は14.6%減で、年平均は2022年から2025年まで4年続けて下がりました。内訳は卸売業が21.7%減、小売業が6.1%減です。

全体値は2020年に大きく下がったあと回復しましたが、2020年に大きく下がった業種と、直近の水準が低い業種は一致しません。以下の数値は、2018年1月から2026年10月までの106か月分の業種別の系列から集計したものです。

## 13業種のうち、2019年の水準を上回るのは5業種

第3次産業活動指数は、サービス産業の生産活動量を指数化した統計です。商業動態統計や特定サービス産業動態統計など複数の統計を組み合わせて作られる加工統計で、金額の系列は物価指数で割って実質化されています。そのため、この指数は売上金額ではなく、取引されたモノやサービスの量を表します。値上げで売上が伸びても取扱量が減っていれば、指数は下がります。

Queriaのデータセットには大分類から細かい品目までが収録されています。このうち日本標準産業分類に対応した13業種と、その合計である「第3次産業総合」を使います。経済産業省が主系列としているのは日本標準産業分類を組み替えた10業種で、13業種は参考系列として公表されているものです。

直近12か月（2025年11月〜2026年10月）の原指数（季節調整をしていない値）の平均が、2019年の平均から何%変わったかを業種別に集計しました。このうち2026年の10か月分は、今後の改定で変わることがあります。この統計の指数は2019年と2020年の2年平均が100になるように作られているため（[2020年基準改定の概要](https://www.meti.go.jp/statistics/tyo/sanzi/result/pdf/b2020_ITA_ovvj.pdf)）、公表値をそのまま業種間で比較すると、2020年に大きく下がった業種ほど2019年の値が高く出ます。この記事の水準は、どの系列も2019年の平均を100として計算し直した値です。

```spec
{
  "plot": [
    {
      "mark": "barX",
      "data": {
        "from": "change_rate"
      },
      "x": "pct",
      "y": "item_name",
      "sort": {
        "y": "data"
      },
      "fill": "#3b82f6",
      "tip": true
    }
  ],
  "xLabel": "2019年平均比（%）",
  "xGrid": true,
  "xZero": true,
  "yLabel": "",
  "yReverse": true,
  "height": 400
}
```

13業種のうち、2019年の水準を上回っているのは5業種です。金融業・保険業が39.1%増で最も大きく、情報通信業が17.6%増、医療・福祉が13.0%増、その他サービス業が12.3%増、不動産業・物品賃貸業が1.6%増です。

減少が大きいのは、学習支援業の21.2%減、複合サービス事業の16.6%減、卸売業・小売業の14.6%減です。宿泊業・飲食サービス業は9.8%減、運輸業・郵便業は9.6%減で、いずれもまだ2019年の水準に届いていません。

2019年を下回る業種でも、下がった時期は異なります。次の節の年平均で見ると、宿泊業・飲食サービス業は2020年に29.5%下がったあと回復しています。卸売業・小売業の2020年の下がり幅は7.6%で全体の7.3%とほぼ同じですが、2022年以降に下がり続けました。

## 卸売業・小売業は2022年から4年続けて下がり、直近12か月は卸売業が21.7%減、小売業が6.1%減

全体値と5業種について、2018年からの年平均の推移を示します。2026年は10か月分しか公表されていないので、年平均は2025年までです。

```spec
{
  "plot": [
    {
      "mark": "axisX",
      "interval": 1
    },
    {
      "mark": "line",
      "data": {
        "from": "yearly"
      },
      "x": "year",
      "y": "total",
      "stroke": {
        "sql": "'第3次産業総合'"
      },
      "strokeWidth": 3,
      "strokeDasharray": "2,3",
      "tip": true
    },
    {
      "mark": "dot",
      "data": {
        "from": "yearly"
      },
      "x": "year",
      "y": "total",
      "tip": true,
      "fill": {
        "sql": "'第3次産業総合'"
      }
    },
    {
      "mark": "line",
      "data": {
        "from": "yearly"
      },
      "x": "year",
      "y": "finance",
      "stroke": {
        "sql": "'金融業、保険業'"
      },
      "tip": true
    },
    {
      "mark": "dot",
      "data": {
        "from": "yearly"
      },
      "x": "year",
      "y": "finance",
      "tip": true,
      "fill": {
        "sql": "'金融業、保険業'"
      }
    },
    {
      "mark": "line",
      "data": {
        "from": "yearly"
      },
      "x": "year",
      "y": "infocomm",
      "stroke": {
        "sql": "'情報通信業'"
      },
      "tip": true
    },
    {
      "mark": "dot",
      "data": {
        "from": "yearly"
      },
      "x": "year",
      "y": "infocomm",
      "tip": true,
      "fill": {
        "sql": "'情報通信業'"
      }
    },
    {
      "mark": "line",
      "data": {
        "from": "yearly"
      },
      "x": "year",
      "y": "retail",
      "stroke": {
        "sql": "'卸売業、小売業'"
      },
      "tip": true
    },
    {
      "mark": "dot",
      "data": {
        "from": "yearly"
      },
      "x": "year",
      "y": "retail",
      "tip": true,
      "fill": {
        "sql": "'卸売業、小売業'"
      }
    },
    {
      "mark": "line",
      "data": {
        "from": "yearly"
      },
      "x": "year",
      "y": "transport",
      "stroke": {
        "sql": "'運輸業、郵便業'"
      },
      "tip": true
    },
    {
      "mark": "dot",
      "data": {
        "from": "yearly"
      },
      "x": "year",
      "y": "transport",
      "tip": true,
      "fill": {
        "sql": "'運輸業、郵便業'"
      }
    },
    {
      "mark": "line",
      "data": {
        "from": "yearly"
      },
      "x": "year",
      "y": "hotel",
      "stroke": {
        "sql": "'宿泊業、飲食サービス業'"
      },
      "tip": true
    },
    {
      "mark": "dot",
      "data": {
        "from": "yearly"
      },
      "x": "year",
      "y": "hotel",
      "tip": true,
      "fill": {
        "sql": "'宿泊業、飲食サービス業'"
      }
    },
    {
      "legend": "color"
    }
  ],
  "colorDomain": [
    "第3次産業総合",
    "金融業、保険業",
    "情報通信業",
    "卸売業、小売業",
    "運輸業、郵便業",
    "宿泊業、飲食サービス業"
  ],
  "colorRange": [
    "#64748b",
    "#3b82f6",
    "#22c55e",
    "#ef4444",
    "#7c3aed",
    "#ec4899"
  ],
  "colorLabel": null,
  "xLabel": "年",
  "xTickFormat": "d",
  "yLabel": "2019年平均=100",
  "yGrid": true,
  "height": 340
}
```

推移は、2020年から2021年に下がったあと上がった業種、2022年以降に下がり続けた業種、2019年を上回った業種の3つに分かれます。

宿泊業・飲食サービス業（ピンク）は2021年に65.0まで落ち、2019年の3分の2以下になりました。グラフの5業種の中では下がり幅が最も大きい業種です。その後は毎年上がり、2025年は90.3です。運輸業・郵便業（紫）も2021年の84.3が底ですが、2023年以降は89.8、90.7、90.9とほぼ横ばいで、2025年も2019年より9.1%低い水準です。

卸売業・小売業（赤）は、2022年以降に下がり続けました。2020年に92.4まで下がったあと、2021年は92.8とほぼ動かず、そこから2022年88.9、2023年87.9、2024年87.1、2025年86.0と、4年続けて下がっています。

「卸売業、小売業」の大分類の下には、卸売業と小売業が別々の系列として収録されています。2つの系列を大分類の値と並べました。

```sql id=table_4
WITH b AS (SELECT item_code, AVG(index_value) AS base FROM meti.tertiary_industry.activity_index_by_industry_monthly WHERE series_type = 'original' AND year = 2019 GROUP BY 1) SELECT t.item_name AS 業種, ROUND(AVG(CASE WHEN t.year = 2020 THEN t.index_value / b.base * 100 END), 1) AS '2020年', ROUND(AVG(CASE WHEN t.year_month BETWEEN '202511' AND '202610' THEN t.index_value / b.base * 100 END), 1) AS '直近12か月' FROM meti.tertiary_industry.activity_index_by_industry_monthly t JOIN b USING (item_code) WHERE t.series_type = 'original' AND t.item_code IN ('K1D000000I', 'JI00000I', 'DD00000I', 'DG00000I') GROUP BY 1 ORDER BY 3
```

```spec
{
  "input": "table",
  "from": "table_4"
}
```

下がり幅が大きいのは卸売業です。2019年平均を100とした直近12か月の値は卸売業が78.3で21.7%減、小売業が93.9で6.1%減です。「卸売業、小売業」の85.4は、この2つの業種を、規模に応じた重みを付けて平均した値です。

小売業は最終消費者への販売、卸売業は企業間の取引です。指数の上では、消費者への販売よりも企業間で取引される量のほうが大きく減っています。卸売業の指数は、商業動態統計の販売額を日本銀行の企業物価指数（輸入物価を含む）で割って作られています（[2020年基準改定の概要](https://www.meti.go.jp/statistics/tyo/sanzi/result/pdf/b2020_ITA_ovvj.pdf)の附表1）。販売額が伸びても、物価指数の上昇がそれを上回れば、指数には物量の減少として出ます。

グラフの5業種のうち、2025年に2019年を上回っているのは2業種です。金融業・保険業（青）は2020年も100.7とほとんど下がらず、以降は毎年上昇して2025年に126.8まで達しました。情報通信業（緑）は2020年に97.0まで下がったものの2022年には2019年を超え、2025年は115.6です。

このグラフは暦年の平均で、直近12か月（2025年11月〜2026年10月）の数値とは期間が異なります。金融業・保険業は暦年2025年が26.8%増、直近12か月が39.1%増です。

## 全体値を最も押し下げたのは卸売業・小売業の3.53ポイント

各業種には産業規模に応じたウエイトが与えられ、合計が10000になります。ウエイトは全体値を計算するときの重みで、その業種がサービス産業に占める大きさの目安にもなります。

```sql id=table_1
WITH j AS (SELECT item_name, weight, year_month, index_value FROM meti.tertiary_industry.activity_index_by_industry_monthly WHERE series_type = 'original' AND item_code LIKE 'J%' AND item_code <> 'J000000I') SELECT item_name AS 業種, CAST(weight AS INTEGER) AS ウエイト, ROUND(AVG(CASE WHEN year_month BETWEEN '202511' AND '202610' THEN index_value END) / AVG(CASE WHEN year_month BETWEEN '201901' AND '201912' THEN index_value END) * 100 - 100, 1) AS '2019年平均比（%）' FROM j GROUP BY 1, weight ORDER BY weight DESC
```

```spec
{
  "input": "table",
  "from": "table_1"
}
```

卸売業・小売業のウエイトは2409で、全体の4分の1近くを占めます。学習支援業は103、複合サービス事業は1です。

各業種の公表値の変化幅にウエイトを掛けて10000で割り、全体値の2019年平均を100とする尺度に直すと、その業種が全体値を何ポイント動かしたか（寄与）が求められます。13業種の寄与を合計すると、全体値の変化幅になります。

```spec
{
  "plot": [
    {
      "mark": "barX",
      "data": {
        "from": "contribution"
      },
      "x": "contrib",
      "y": "item_name",
      "sort": {
        "y": "data"
      },
      "fill": "#3b82f6",
      "tip": true
    }
  ],
  "xLabel": "全体値への寄与（ポイント）",
  "xGrid": true,
  "xZero": true,
  "yLabel": "",
  "yReverse": true,
  "height": 400
}
```

全体値は2019年平均を100として直近12か月が102.0で、変化幅は2.0ポイントでした。この内訳を見ると、押し上げ側は金融業・保険業が2.99ポイント、情報通信業が2.00ポイント、医療・福祉が1.49ポイント、その他サービス業が0.94ポイント、不動産業・物品賃貸業が0.18ポイントです。

押し下げ側で最も大きいのは卸売業・小売業の3.53ポイントで、他のすべての押し下げ要因を合計した約2.0ポイントより大きくなっています。変化率では学習支援業の21.2%減が最大でしたが、ウエイトが103なので、全体値を押し下げた幅は0.23ポイントです。卸売業・小売業は14.6%減と率では3番目ですが、ウエイトが2409と大きいため、全体値を最も大きく押し下げています。

全体値の2.0ポイントの上昇は、押し上げ側の合計7.60ポイントから押し下げ側の合計5.57ポイントを引いた値です。金融業・保険業と情報通信業の2業種の合計は4.99ポイントで、卸売業・小売業の3.53ポイントの押し下げを上回っています。

## 季節調整済指数の底は2020年5月の83.9で、2026年10月は102.9

ここまでの数値は原指数の年平均か12か月平均で、季節の影響は受けません。月ごとの変化は季節調整済指数で確認します。このデータには、系列種別（`series_type`）として原指数（`original`）と季節調整済指数（`seasonally_adjusted`）の2つが収録されています。原指数は観測されたままの値で、季節調整済指数はそこから毎年繰り返す季節変動を取り除いた値です。全体値で両者を並べました。

```spec
{
  "plot": [
    {
      "mark": "axisX",
      "interval": 1
    },
    {
      "mark": "line",
      "data": {
        "from": "total_monthly"
      },
      "x": "t",
      "y": "original",
      "stroke": {
        "sql": "'原指数'"
      },
      "strokeWidth": 1,
      "tip": true
    },
    {
      "mark": "line",
      "data": {
        "from": "total_monthly"
      },
      "x": "t",
      "y": "adjusted",
      "stroke": {
        "sql": "'季節調整済指数'"
      },
      "strokeWidth": 3,
      "tip": true
    },
    {
      "legend": "color"
    }
  ],
  "colorDomain": [
    "原指数",
    "季節調整済指数"
  ],
  "colorRange": [
    "#bfdbfe",
    "#2563eb"
  ],
  "colorLabel": null,
  "xLabel": "年",
  "xTickFormat": "d",
  "yLabel": "2019年平均=100",
  "yGrid": true,
  "height": 280
}
```

薄い線の原指数は毎月上下に振れており、前月と比較しても、水準が変わったのか季節による変動なのかを判断できません。濃い線の季節調整済指数はこの振れを取り除いてあり、水準の変化だけが残ります。

季節調整済指数で見ると、底は2020年5月の83.9でした。2019年平均より16.1%低い水準です。その後は緩やかに回復し、2026年10月は102.9と、2019年平均を上回っています。2026年に入ってからの10か月は、101.4から103.0の範囲で推移しています。

ここで使っている全体値は、業種別の季節調整済指数を加重平均した「第3次産業総合」（`K1D000000I`）で、経済産業省が公表値としている系列です。[統計の概要](https://www.meti.go.jp/statistics/tyo/sanzi/gaiyo.html)のとおり、当月分の公表時に過去3か月分が遡って計算し直され、毎年2月分の公表時には前年の1年分がまとめて補正されます。2026年の各月の値は、まだ確定していません。

季節変動の大きさは業種によって異なります。2023年から2025年の月別平均をとり、13業種それぞれの最大と最小の幅を並べます。

```sql id=table_3
WITH b AS (SELECT item_code, AVG(index_value) AS base FROM meti.tertiary_industry.activity_index_by_industry_monthly WHERE series_type = 'original' AND year = 2019 GROUP BY 1), m AS (SELECT t.item_name, t.month, AVG(t.index_value / b.base * 100) AS v FROM meti.tertiary_industry.activity_index_by_industry_monthly t JOIN b USING (item_code) WHERE t.series_type = 'original' AND t.year BETWEEN 2023 AND 2025 AND t.item_code LIKE 'J%' AND t.item_code <> 'J000000I' GROUP BY 1, 2) SELECT item_name AS 業種, ROUND(MAX(v), 1) AS '月別平均の最大', ROUND(MIN(v), 1) AS '月別平均の最小', ROUND(MAX(v) - MIN(v), 1) AS '幅' FROM m GROUP BY 1 ORDER BY 4 DESC, 1
```

```spec
{
  "input": "table",
  "from": "table_3"
}
```

幅が最も大きいのは情報通信業の50.2ポイント、最も小さいのは医療・福祉の8.8ポイントです。この2業種の月別平均を並べます。

```spec
{
  "plot": [
    {
      "mark": "axisX",
      "interval": 1
    },
    {
      "mark": "line",
      "data": {
        "from": "seasonal"
      },
      "x": "month",
      "y": "infocomm",
      "stroke": {
        "sql": "'情報通信業'"
      },
      "tip": true
    },
    {
      "mark": "dot",
      "data": {
        "from": "seasonal"
      },
      "x": "month",
      "y": "infocomm",
      "tip": true,
      "fill": {
        "sql": "'情報通信業'"
      }
    },
    {
      "mark": "line",
      "data": {
        "from": "seasonal"
      },
      "x": "month",
      "y": "health",
      "stroke": {
        "sql": "'医療、福祉'"
      },
      "tip": true
    },
    {
      "mark": "dot",
      "data": {
        "from": "seasonal"
      },
      "x": "month",
      "y": "health",
      "tip": true,
      "fill": {
        "sql": "'医療、福祉'"
      }
    },
    {
      "legend": "color"
    }
  ],
  "colorDomain": [
    "情報通信業",
    "医療、福祉"
  ],
  "colorRange": [
    "#22c55e",
    "#7c3aed"
  ],
  "colorLabel": null,
  "xLabel": "月",
  "yLabel": "2019年平均=100",
  "yGrid": true,
  "height": 240
}
```

情報通信業は3月が148.1と突出し、5月の97.9とは50ポイント以上開きます。6月・9月・12月にも山があり、四半期末の月が高くなる形です。一方の医療・福祉は103.0から111.8の範囲で、振れ幅は13業種で最も小さくなっています。

2月から3月にかけて、情報通信業は44.7ポイント、医療・福祉は8.8ポイント上がります。原指数の前月比には、この季節変動が含まれます。月次で水準を比較するなら季節調整済指数、1年を通した活動量なら原指数の12か月平均が季節の影響を受けません。

## まとめ

- 直近12か月の全体値は2019年平均を2.0ポイント上回るが、13業種のうち2019年を上回るのは5業種で、押し上げた7.60ポイントのうち4.99ポイントは金融業・保険業と情報通信業によるもの
- 卸売業・小売業の年平均は2022年から4年続けて下がり、直近12か月は全体値を3.53ポイント押し下げている。卸売業は21.7%減、小売業は6.1%減
- 変化率と全体への寄与は順位が一致しない。変化率の下げが最大の学習支援業が全体値を押し下げた幅は0.23ポイント

全体値が2019年を2.0ポイント上回る同じ12か月に、卸売業の指数は2019年より21.7%低い水準にあります。卸売業の事業者には、全体値の回復はそのまま当てはまりません。

## データの出典

本記事は経済産業省の[第3次産業活動指数](https://www.meti.go.jp/statistics/tyo/sanzi/index.html)（2020年基準）の月次系列を、2026年12月28日時点で集計しています。対象期間は2018年1月から2026年10月までの106か月で、全国値のみです。基準時とウエイト、卸売業のデフレータは[2020年基準改定の概要](https://www.meti.go.jp/statistics/tyo/sanzi/result/pdf/b2020_ITA_ovvj.pdf)、遡及改定と年間補正は[統計の概要](https://www.meti.go.jp/statistics/tyo/sanzi/gaiyo.html)によります。

Queriaは、経済産業省の第3次産業活動指数を、原指数と季節調整済指数を同じテーブルにまとめ、業種コード・業種名・ウエイトを列に持たせた形で公開しています。本記事で使った[第3次産業活動指数のテーブル](/datasets/queria/meti/tertiary_industry/activity_index_by_industry_monthly)から、大分類の下にある細かい品目まで降りて、自分の業界に近い系列の動きを確認できます。

```sql id=total_monthly
WITH b AS (SELECT AVG(index_value) AS base FROM meti.tertiary_industry.activity_index_by_industry_monthly WHERE item_code = 'K1D000000I' AND series_type = 'original' AND year = 2019) SELECT CAST(t.year AS DOUBLE) + (t.month - 1) / 12.0 AS t, ROUND(MAX(CASE WHEN t.series_type = 'original' THEN t.index_value END) / b.base * 100, 1) AS original, ROUND(MAX(CASE WHEN t.series_type = 'seasonally_adjusted' THEN t.index_value END) / b.base * 100, 1) AS adjusted FROM meti.tertiary_industry.activity_index_by_industry_monthly t CROSS JOIN b WHERE t.item_code = 'K1D000000I' AND t.year_month <= '202610' GROUP BY 1, b.base ORDER BY 1
```

```sql id=seasonal
WITH b AS (SELECT item_code, AVG(index_value) AS base FROM meti.tertiary_industry.activity_index_by_industry_monthly WHERE series_type = 'original' AND year = 2019 GROUP BY 1) SELECT t.month, ROUND(AVG(CASE WHEN t.item_code = 'JG00000I' THEN t.index_value / b.base * 100 END), 1) AS infocomm, ROUND(AVG(CASE WHEN t.item_code = 'JP00000I' THEN t.index_value / b.base * 100 END), 1) AS health FROM meti.tertiary_industry.activity_index_by_industry_monthly t JOIN b USING (item_code) WHERE t.series_type = 'original' AND t.year BETWEEN 2023 AND 2025 AND t.item_code IN ('JG00000I', 'JP00000I') GROUP BY 1 ORDER BY 1
```

```sql id=change_rate
WITH j AS (SELECT item_name, year_month, index_value FROM meti.tertiary_industry.activity_index_by_industry_monthly WHERE series_type = 'original' AND item_code LIKE 'J%' AND item_code <> 'J000000I') SELECT item_name, ROUND(AVG(CASE WHEN year_month BETWEEN '202511' AND '202610' THEN index_value END) / AVG(CASE WHEN year_month BETWEEN '201901' AND '201912' THEN index_value END) * 100 - 100, 1) AS pct FROM j GROUP BY 1 ORDER BY pct DESC
```

```sql id=yearly
WITH b AS (SELECT item_code, AVG(index_value) AS base FROM meti.tertiary_industry.activity_index_by_industry_monthly WHERE series_type = 'original' AND year = 2019 GROUP BY 1) SELECT t.year, ROUND(AVG(CASE WHEN t.item_code = 'K1D000000I' THEN t.index_value / b.base * 100 END), 1) AS total, ROUND(AVG(CASE WHEN t.item_code = 'JI00000I' THEN t.index_value / b.base * 100 END), 1) AS retail, ROUND(AVG(CASE WHEN t.item_code = 'JJ00000I' THEN t.index_value / b.base * 100 END), 1) AS finance, ROUND(AVG(CASE WHEN t.item_code = 'JG00000I' THEN t.index_value / b.base * 100 END), 1) AS infocomm, ROUND(AVG(CASE WHEN t.item_code = 'JH00000I' THEN t.index_value / b.base * 100 END), 1) AS transport, ROUND(AVG(CASE WHEN t.item_code = 'JM00000I' THEN t.index_value / b.base * 100 END), 1) AS hotel FROM meti.tertiary_industry.activity_index_by_industry_monthly t JOIN b USING (item_code) WHERE t.series_type = 'original' AND t.year BETWEEN 2018 AND 2025 GROUP BY t.year ORDER BY t.year
```

```sql id=contribution
WITH tb AS (SELECT AVG(index_value) AS base FROM meti.tertiary_industry.activity_index_by_industry_monthly WHERE item_code = 'K1D000000I' AND series_type = 'original' AND year = 2019), j AS (SELECT item_name, weight, year_month, index_value FROM meti.tertiary_industry.activity_index_by_industry_monthly WHERE series_type = 'original' AND item_code LIKE 'J%' AND item_code <> 'J000000I') SELECT j.item_name, ROUND((AVG(CASE WHEN year_month BETWEEN '202511' AND '202610' THEN index_value END) - AVG(CASE WHEN year_month BETWEEN '201901' AND '201912' THEN index_value END)) * weight / 10000 / tb.base * 100, 2) AS contrib FROM j CROSS JOIN tb GROUP BY j.item_name, weight, tb.base ORDER BY contrib DESC
```
