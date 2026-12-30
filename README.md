# TeslaMHSeriesCollection

チェコスロバキアの TESLA 製 MH シリーズを、刻印に対応する型番とロジック番号の両方から引ける資料集です。**567型番・230種類のロジック番号**を17分類に整理しています。計画品や調査候補を含むため、製造が確認された品種数とは異なります。

## できること

![刻印の型番ひとつから、型番一覧・番号別索引・他系列との対応表・レア度・資料・回路の 6 つへ同じ型番でたどれる。分類・対応表・型番ページは overview/ の公開マスターから生成する](docs/design/images/collection_features.png)

| 調べたいこと | 入口 |
|---|---|
| 型番の機能・外形・確認できた資料 | [型番一覧](usage/index.md) |
| 同じロジック番号を持つ品 | [番号別索引](usage/checklist.md) |
| 74系・4000系・汎用DIPとの比較 | [対応表 JSON](overview/compatible_part_numbers.json) |
| 独自型番の詳細 | [MH102 乗算器](docs/mh102.md) · [MH103 キーボード制御](usage/parts/MH103/MH103.md) · [MHB192 表示用デコーダ](usage/parts/MHB192/MHB192.md) |
| 入手性と判断の保留 | [レア度](docs/rarity.md) |
| 出力段とゲートの接続 | [TeslaMHSeriesStructure](https://github.com/radiann-kswg/TeslaMHSeriesStructure) |

番号別索引は主番号と比較先の両方を掲載します。例として [MHF4051B](usage/parts/MHF4051B/MHF4051B.md) は 4051 と 74x4051 から引けます。[WEMA の対照表](https://oldcrap.org/wp-content/uploads/2023/05/service-chip-soviet-replacements-1983.pdf#page=17)にのみ見える型番は調査候補です。[収録基準と保留](work-in-progress/2026-12-30_crossref.md)も参照してください。

## 型番の読み方

![MH74S03S を MH・74・S・03・S に分け、系列・温度・回路・番号・信頼性の区分として読む。標準 TTL と CMOS 4000 の接頭辞ごとの使用温度と、読み違えやすい MH7403S・MHF4030B・MHB4032・MHB192 の検索キー](docs/design/images/part_number.png)

[1989年版の標準 TTL 表](https://teslakatalog.cz/download/tesla_katalog_5_1989_bw.pdf#page=729) で MH54 は −55〜125 °C、MH84 は −25〜85 °C、MH74 は 0〜70 °C の区分です。[CMOS 4000 表](https://teslakatalog.cz/download/tesla_katalog_5_1989_bw.pdf#page=738) では MHB4… が 0〜70 °C、MHF4… が −40〜85 °C、MHC4… が −55〜125 °C です。この規則を同じ接頭辞のメモリや独自番号まで広げることはできません。

- [MH74S03S](usage/parts/MH74S03S/MH74S03S.md) の中央の S はショットキー系列、末尾の S は信頼性区分です。[1986年版の表](https://teslakatalog.cz/download/tesla_katalog_1_1986_bw.pdf#page=118)を参照してください。MH7403S とどちらも `74x03` を検索キーに使います。
- [MHF4030B](usage/parts/MHF4030B/MHF4030B.md) のキーは `4030` です。[MHB4032](usage/parts/MHB4032/MHB4032.md) はシフトレジスタの独自番号として扱います。
- MH3214 は 8214・74x414、MH3216 は 8216・74x416 と比較できます。端子・電源・入出力条件は個別に照合してください。

## 収録範囲

[公開マスター](overview/tesla_mh_series_ic_overview.json) の `PartNumber` は TESLA 型番、`LogicNumber` は横断検索用のキーです。74系が338型番、4000系が90型番、元の型番をキーにしたものが139型番です。ファイル名だけは型番中の `/` を `_` に替えています。

`CompatiblePartNumbers` は他系列のマスターに存在する比較候補です。7400に375件、4000に85件、VariousDIPに10件の計470対応です。未収録の番号は `ExternalNumbers` に分けました。対応先に共通するピン表は各系列の資料を参照してください。

| Verification | 件数 | 資料から分かること |
|---|---:|---|
| catalog-function | 506 | 機能記載あり。全端子や電気特性の照合は別途必要 |
| catalog-number | 6 | 型番を確認。機能は同系列からの比較候補 |
| preliminary | 6 | 予備資料 |
| planned | 24 | 計画品。年次注記は量産開始の証明には使わない |
| announcement | 2 | 予告 |
| grouped | 2 | 複数の表記をまとめた掲載 |
| research-lead | 21 | 二次情報のみ。メーカー型番の確認待ち |

資料の版とページ対応は[出典案内](datasheets/README.md)に記載しています。

## 取得と検証

Python 3.10 以上の標準ライブラリを使います。通常の検査ではファイルを書き換えません。

```sh
git submodule update --init --recursive structures
python scripts/check_overview.py
python -m unittest discover -s scripts
```

マスター、[資料台帳](datasheets/catalogs.json)、[公開査定根拠](docs/rarity-evidence.json)の変更後は `python scripts/check_overview.py --apply` で分類・対応表・型番ページ・出典一覧を再生成します。他系列の作業コピーを隣に置いた場合は次のように検査できます。

```sh
python scripts/check_overview.py --crossref ../7400SeriesCollection/overview/7400_series_ic_overview.json ../4000SeriesCollection/overview/4000_series_ic_overview.json ../VariousDIPSeriesCollection/overview/various_dip_series_ic_overview.json
```

[台帳の空雛形](getstarting.example/README.md) · [作業記録](work-in-progress/2026-12-30_catalog.md) · [MIT](LICENSE) · [SOUL.md の利用条件](ROLEPLAY-LICENSE.md)
