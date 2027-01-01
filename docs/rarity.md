# TESLA MH のレア度

世界的にほぼすべての人が入手できる場合は、在庫・価格・相場の制約で評価します。生産停止中または再入荷未定では N+・R+・SR+・UR を使います。一部の個人・法人しか入手できない場合は供給状態を問わず LU、世界的に誰も入手できない廃盤は XU です。根拠不足は保留します。[全件の再査定記録](../work-in-progress/2027-01-01_world-rarity.md)を参照してください。

567型番。現行の保存値は未判定 407件、Rare 155件、SuperRare 3件、ManiacRare(SSR) 2件。以下の日付別の記録は各時点の結果です。

## 2027-01-01 JST の追記

[未判定の一次照合と抜き取り](../work-in-progress/2027-01-01_rarity-next.md)で11品を暫定 Rare としました。[KONDIK](https://www.kondik.cz/io-mhb4099/) の7品は TESLA 名義の単品表示と正の数量を確認し、外形は TESLA Katalog 5（1989年）の頁を目視して照合しました。うち6品はマスターの外形を「外形未照合」から頁の表記へ改めています。ほか4品は販売ページに DIL 外形の記載がある専門店の表示です。MHB7106 と MHB9200 は販売ページに外形の記載が無く、保留のままです。同日、販売店の表示価格を公開根拠の全件から外しました。以下の節にある「単価」の語は、査定のときに確かめた項目の名前で、金額はこの資料と[型番別の根拠](rarity-evidence.json)に載せていません。

## 2026-12-31 JST の再査定

[TESLA の資料と販売条件を照合](../work-in-progress/2026-12-31_scarcity.md)し、[KONDIK](https://www.kondik.cz/io-mh74als20/) と [mkompleks.ru](https://mkompleks.ru/brand/tesla-i-) の販売表示で9品を Rare としました。MH74ALS20 は他店の重複行を除外しました。

[MH54ALS40](https://www.soucastka.cz/mh54als40-tesla-io-dil?ItemIdx=628)、[MH8400S](https://www.soucastka.cz/mh8400s?ItemIdx=284)、[MH8404](https://www.soucastka.cz/mh8404?ItemIdx=296) は別日に再確認した単品表示が順に1、1、2個。専門店・個人市場を照合し、同一型番の小口販売先が限られるため Rare から SuperRare に変更しました。

[MHB1012C の終了済み出品](https://aukro.cz/integrovany-obvod-tesla-mhb1012c-7007209211)と[専門店の掲載](https://www.hezkyden.cz/shop/tesla-periferni-obvody/)、[MHB5514 の欠品](https://www.soucastka.cz/neni-skladem-mhb5514?ItemIdx=2523)と[別店の掲載](https://www.hezkyden.cz/shop/tesla-pameti-ram/)を照合しました。型番を指定した調査でも単品を確保できる販売先を確認できず、両品を ManiacRare(SSR) としました。「–」は数量不明とし、欠品と区別しています。

## 2026-12-30 JST の調査

初回は559型番を点検し、旧版の14件と追加71件の計85件を暫定 Rare としました。

[海外専門店の例](https://www.hezkyden.cz/shop/tesla-mh74alsxx/)で完全型番、DIL 外形、単価、正の概算数量がそろい、資料と明確に矛盾しない場合に専門流通としました。実在庫、日本の個人への配送、製造継続は未確認です。外形不一致・記載不足・同一型番の重複で26件を保留し、残り448件では判定に使える販売記録を登録していません。

その後、対象を567型番に広げ、[Součástka の商品別表示](https://www.soucastka.cz/mh5400s?ItemIdx=286)で TESLA 名義の完全型番・単価・正の数量を確認した53件を暫定 Rare としました。外形は[登録済みの TESLA Katalog 5（1989年）](../datasheets/catalogs.json)で機能と DIL 外形を確認した品に限り、販売ページとカタログの該当頁を分けて記録しました。販売品の端子数・状態、実在庫、日本配送、製造終了は未確認です。

未判定429件のうち67件は表示の矛盾、外形・メーカーの裏付け不足、中古やセット販売等で保留しました。初回の保留26件を含みます。ほか362件は個別の入手性が未査定です。

## 再査定の目安

[共通手順](https://github.com/radiann-kswg/7400SeriesCollection/blob/main/docs/rarity-appraisal.md)と[11区分](../schemas/rarity.enum.json)を使います。Tesla の評価単位は `PartNumber` です。他社互換品や同じ `LogicNumber` の流通を合算しません。

- 広域の個人向け供給と地域が限定される供給を区別します。
- 例として [MH74S201E](https://www.hezkyden.cz/shop/tesla-pameti-ram/) は DIL-16 の表示5個です。1店の概数だけでは供給全体の希少性を確定できません。[MH3002](https://www.hezkyden.cz/shop/tesla-procesorove-obvody/) は別の出品もあり、[MHB192](https://www.soucastka.cz/mhb192?ItemIdx=68) にも別店の表示があります。日本向けの通常流通は未確認です。
- 生産停止中または再入荷未定なら N+・R+・SR+・UR 側を検討します。単なる欠品は除外します。
