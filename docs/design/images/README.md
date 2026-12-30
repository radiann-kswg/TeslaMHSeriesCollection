# 概要の図

[README](../../../README.md) の図は、資料を探すための模式図です。ピン配置や定格を決めるときは、型番ページから資料を開いてください。

- 正本ではありません。内容の正本は下の表の「対応する箇所」です。食い違ったら正本を正とし、図を直します。
- 件数は図に入れていません。増えるたびに図が古くなるためです。

| ファイル | アートボード | 内容 | 対応する箇所 |
|---|---|---|---|
| [collection_features.png](collection_features.png) | `TeslaFeatures` | 刻印の型番から、`usage/index.md`・`usage/checklist.md`・`overview/compatible_part_numbers.json`・`docs/rarity.md`・`datasheets/`・`structures/` へたどれる | `README.md`「できること」「取得と検証」 |
| [part_number.png](part_number.png) | `TeslaNumber` | MH74S03S を 5 つに分けて読む。標準 TTL と CMOS 4000 の使用温度の区分と、読み違えやすい型番 4 例 | `README.md`「型番の読み方」、[型番一覧](../../../usage/index.md) |

書き出し: 2026-12-30。

## 制作と差し替え

- 編集元は Claude Design のキャンバス「TeslaMHSeriesCollection README 図解」（https://claude.ai/artifact/PtaaQ2r7rGtGXN3FaXfWso）です。図を直すときは、アートボードを直してから書き出し直します。PNG を画像編集で直しません。
- PNG は幅 1128 px を 2 倍の解像度で書き出し、64 色に減色しています。
- 見た目は 7400・4000・K155 の図と同じ基板風です（基板の緑、白いシルク、金の線、水色の補足）。できることの図では、太い枠が入口の一覧と別リポジトリの回路、破線の枠がデータの出どころです。
- 書体は患者長ひっく（hicc）さんのドット文字で、本文がマルミーニャ（x12y12pxMaruMinya）、型番・信号名・ファイル名がでんきチップ（x8y12pxDenkiChip）です。どちらも SIL OFL 1.1。フォントのファイルはこのリポジトリに入れず、画像に描くだけです。
- 図を直すときは、図の中の型番・検索キー・温度の区分と、README の代替テキストを、マスターと資料の頁に照合してください。
