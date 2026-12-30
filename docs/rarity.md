# TESLA MH のレア度

2026-12-30 JST に [559型番](../usage/index.md)を点検し、**85件を暫定 Rare、474件を未判定**としました。旧版の型番14件と追加71件に初めて値を設定しました。[公開根拠111件](rarity-evidence.json)には販売表示の確認日、外形、表示数量、判定・保留理由を記録しています。

[海外専門店の例](https://www.hezkyden.cz/shop/tesla-mh74alsxx/)で完全型番、DIL 外形、単価、正の概算数量がそろい、資料と明確に矛盾しない場合に専門流通としました。実在庫、日本の個人への配送、製造継続は未確認です。外形不一致・記載不足・同一型番の重複で26件を保留し、残り448件では判定に使える販売記録を登録していません。

## 再査定の目安

[共通手順](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/docs/rarity-appraisal.md)と[10区分](../schemas/rarity.enum.json)を使います。Tesla の評価単位は `PartNumber` です。他社互換品や同じ `LogicNumber` の流通を合算しません。

- 国内通常流通を示せれば Normal、複数経路を調べても極めてまれな流通なら SuperRare を検討します。
- 例として [MH74S201E](https://www.hezkyden.cz/shop/tesla-pameti-ram/) は DIL-16 の表示5個です。1店の概数だけでは供給全体の希少性を確定できません。[MH3002](https://www.hezkyden.cz/shop/tesla-procesorove-obvody/) は別の出品もあり、[MHB192](https://www.soucastka.cz/mhb192?ItemIdx=68) にも別店の表示があります。日本向けの通常流通は未確認です。
- 型番・外形の生産終了を確認した場合は Normal → Normal+、Rare → Abolition(R+)、SuperRare → Maniac(SR+) とします。旧版掲載、終息予定、店舗の在庫限りだけでは変更しません。
