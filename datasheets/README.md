# 出典の追い方

[資料台帳](catalogs.json)には参照日（JST）、版、バイト数、参照したファイルの SHA-256 を保存しています。[型番別出典](datasheet_sources.json)はメーカー資料を参照できる546件です。ページ番号のリンクは PDF の先頭を1頁とします。

- [TESLA Katalog 1（1986）](https://teslakatalog.cz/download/tesla_katalog_1_1986_bw.pdf#page=118) の参照本文は印刷頁に1を加えた PDF 頁です。巻末の索引は印刷14〜18頁、PDF774〜778頁です。
- [TESLA Katalog 5（1989）](https://teslakatalog.cz/download/tesla_katalog_5_1989_bw.pdf#page=721) の参照本文は印刷頁と PDF 頁が一致します。巻末の XXIX〜XXXI は PDF875〜877頁、広告は PDF843頁を参照します。供給元の P は Piešťany、R は Rožnov、T は Třinec。表の終了予定と現在の生産終了を区別します。
- [MHB 8804 の資料](https://www.tvsat.com.pl/pdf/m/mhb8804_tesla.pdf#page=1) は版不明の合冊画像です。PDF1頁に印刷91〜93、172〜173頁が含まれます。

初版の補助リンクには再取得時に HTTP 403 となったものがあります。各行の先頭に今回照合した資料を置き、旧リンクをメーカー照合済みの出典一覧から外しています。通信時に証明書の検証を完了できなかった資料を含みます。ハッシュは参照した複製の識別用です。原本との同一性の保証には使えません。
