# DiscountCalculatorTest カバレッジレビュー

## メタ情報

| | テストファイル | テスト対象ファイル |
|---|---|---|
| ファイル | [DiscountCalculatorTest.java](vscode://file//Users/pawndeveloper/workspace/claudecode-skills/sample/java-test-coverage-review/src/test/java/com/example/sample/DiscountCalculatorTest.java) | [DiscountCalculator.java](vscode://file//Users/pawndeveloper/workspace/claudecode-skills/sample/java-test-coverage-review/src/main/java/com/example/sample/DiscountCalculator.java) |
| レポート生成時刻 | 2026-12-20 23:20:19 | - |
| 最終コミット | （未コミット） | （未コミット） |
| コミットメッセージ | - | - |
| コミット日時 | - | - |
| 未コミット変更あり | true | true |

> ⚠️ 両ファイルともリポジトリに未コミットの新規追加ファイルです。本レポートは作業ツリー上の最新内容（コミット前の状態）を解析して作成しています。

対象メソッド: `DiscountCalculator#calculateDiscountedPrice` ([DiscountCalculator.java:15](vscode://file//Users/pawndeveloper/workspace/claudecode-skills/sample/java-test-coverage-review/src/main/java/com/example/sample/DiscountCalculator.java:15))

## フローチャート

```mermaid
flowchart TD
    classDef c0_none fill:#ffcccc,stroke:#cc0000,color:#000000
    classDef c0_only fill:#fff3b0,stroke:#cc9900,color:#000000
    classDef c1_ok   fill:#cceeff,stroke:#0099cc,color:#000000
    classDef c2_ok   fill:#99ccff,stroke:#0033cc,color:#000000

    N1{"itemPrices == null<br/>|| itemPrices.isEmpty()"}
    N2(["throw IllegalArgumentException"])
    N3["total = 0"]
    N4{{"for price : itemPrices"}}
    N5{"price == null<br/>|| price &lt; 0"}
    N6(["continue"])
    N7["total += price"]
    N8["discountRate = 0"]
    N9{"memberRank != null"}
    N10{"memberRank.equals(GOLD)"}
    N11["discountRate = 20"]
    N12{"memberRank.equals(SILVER)"}
    N13["discountRate = 10"]
    N14["discounted = total - total*discountRate/100"]
    N15{"hasCoupon"}
    N16["discounted -= 500"]
    N17{"discounted &lt; 0"}
    N18(["return discounted"])
    N19(["return 0"])

    N1 -- true --> N2
    N1 -- false --> N3
    N3 --> N4
    N4 -- 要素あり --> N5
    N5 -- true --> N6
    N6 --> N4
    N5 -- false --> N7
    N7 --> N4
    N4 -- 終了 --> N8
    N8 --> N9
    N9 -- true --> N10
    N9 -- false --> N14
    N10 -- true --> N11
    N10 -- false --> N12
    N12 -- true --> N13
    N12 -- false --> N14
    N11 --> N14
    N13 --> N14
    N14 --> N15
    N15 -- true --> N16
    N15 -- false --> N17
    N16 --> N17
    N17 -- true --> N19
    N17 -- false --> N18

    class N1 c1_ok
    class N2 c1_ok
    class N3 c1_ok
    class N4 c0_only
    class N5 c0_only
    class N6 c0_none
    class N7 c0_only
    class N8 c1_ok
    class N9 c1_ok
    class N10 c0_only
    class N11 c1_ok
    class N12 c0_none
    class N13 c0_none
    class N14 c1_ok
    class N15 c1_ok
    class N16 c1_ok
    class N17 c0_only
    class N18 c1_ok
    class N19 c0_none
```

凡例: 🔴 赤=C0未達 / 🟡 黄=C0のみ / 🔵 水色=C1達成 / 🔷 青=C2達成

対応するテストメソッド（以下T1〜T4で参照）:

| ID | テストメソッド名 |
|---|---|
| T1 | `会員ランクなしクーポンなしの場合は割引なしで合計金額を返す` |
| T2 | `GOLD会員は20パーセント割引される` |
| T3 | `クーポン利用時は一律500円引きされる` |
| T4 | `itemPricesがnullの場合は例外をスローする` |

## ノード別カバレッジ表

| ノードID | 内容（条件/処理） | 行 | 判定 | 担保しているテストメソッド |
|---|---|---|---|---|
| N1 | `itemPrices == null \|\| itemPrices.isEmpty()` | [16](vscode://file//Users/pawndeveloper/workspace/claudecode-skills/sample/java-test-coverage-review/src/main/java/com/example/sample/DiscountCalculator.java:16) | 🔵 | T1,T2,T3(false) / T4(true) |
| N2 | `throw IllegalArgumentException` | [17](vscode://file//Users/pawndeveloper/workspace/claudecode-skills/sample/java-test-coverage-review/src/main/java/com/example/sample/DiscountCalculator.java:17) | 🔵 | T4 |
| N3 | `total = 0` | [20](vscode://file//Users/pawndeveloper/workspace/claudecode-skills/sample/java-test-coverage-review/src/main/java/com/example/sample/DiscountCalculator.java:20) | 🔵 | T1,T2,T3 |
| N4 | `for (Integer price : itemPrices)` | [21](vscode://file//Users/pawndeveloper/workspace/claudecode-skills/sample/java-test-coverage-review/src/main/java/com/example/sample/DiscountCalculator.java:21) | 🟡 | T1,T2,T3（いずれも要素数2＝「複数回」のみ。「1回」のテストなし。「0回」は`itemPrices.isEmpty()`がN1で例外になるため構造的に到達不可） |
| N5 | `price == null \|\| price < 0` | [22](vscode://file//Users/pawndeveloper/workspace/claudecode-skills/sample/java-test-coverage-review/src/main/java/com/example/sample/DiscountCalculator.java:22) | 🟡 | T1,T2,T3（すべてfalse側のみ。true側＝null/負数要素を含むテストなし） |
| N6 | `continue` | [23](vscode://file//Users/pawndeveloper/workspace/claudecode-skills/sample/java-test-coverage-review/src/main/java/com/example/sample/DiscountCalculator.java:23) | 🔴 | なし |
| N7 | `total += price` | [25](vscode://file//Users/pawndeveloper/workspace/claudecode-skills/sample/java-test-coverage-review/src/main/java/com/example/sample/DiscountCalculator.java:25) | 🟡 | T1,T2,T3（ループ本体のためN4の判定（🟡）を継承） |
| N8 | `discountRate = 0` | [28](vscode://file//Users/pawndeveloper/workspace/claudecode-skills/sample/java-test-coverage-review/src/main/java/com/example/sample/DiscountCalculator.java:28) | 🔵 | T1,T2,T3 |
| N9 | `memberRank != null` | [29](vscode://file//Users/pawndeveloper/workspace/claudecode-skills/sample/java-test-coverage-review/src/main/java/com/example/sample/DiscountCalculator.java:29) | 🔵 | T1,T3(false) / T2(true) |
| N10 | `memberRank.equals("GOLD")` | [30](vscode://file//Users/pawndeveloper/workspace/claudecode-skills/sample/java-test-coverage-review/src/main/java/com/example/sample/DiscountCalculator.java:30) | 🟡 | T2(true)。false側（SILVER等でN10まで到達し、かつfalseになるケース）を踏むテストなし |
| N11 | `discountRate = 20` | [31](vscode://file//Users/pawndeveloper/workspace/claudecode-skills/sample/java-test-coverage-review/src/main/java/com/example/sample/DiscountCalculator.java:31) | 🔵 | T2 |
| N12 | `memberRank.equals("SILVER")` | [32](vscode://file//Users/pawndeveloper/workspace/claudecode-skills/sample/java-test-coverage-review/src/main/java/com/example/sample/DiscountCalculator.java:32) | 🔴 | なし（到達するテストが1件もない） |
| N13 | `discountRate = 10` | [33](vscode://file//Users/pawndeveloper/workspace/claudecode-skills/sample/java-test-coverage-review/src/main/java/com/example/sample/DiscountCalculator.java:33) | 🔴 | なし |
| N14 | `discounted = total - total*discountRate/100` | [37](vscode://file//Users/pawndeveloper/workspace/claudecode-skills/sample/java-test-coverage-review/src/main/java/com/example/sample/DiscountCalculator.java:37) | 🔵 | T1,T2,T3 |
| N15 | `hasCoupon` | [39](vscode://file//Users/pawndeveloper/workspace/claudecode-skills/sample/java-test-coverage-review/src/main/java/com/example/sample/DiscountCalculator.java:39) | 🔵 | T1,T2(false) / T3(true) |
| N16 | `discounted -= 500` | [40](vscode://file//Users/pawndeveloper/workspace/claudecode-skills/sample/java-test-coverage-review/src/main/java/com/example/sample/DiscountCalculator.java:40) | 🔵 | T3 |
| N17 | `discounted < 0`（`Math.max`相当の実質分岐） | [43](vscode://file//Users/pawndeveloper/workspace/claudecode-skills/sample/java-test-coverage-review/src/main/java/com/example/sample/DiscountCalculator.java:43) | 🟡 | T1,T2,T3（すべてfalse側。0円に丸められるtrue側のテストなし） |
| N18 | `return discounted`（0以上） | [43](vscode://file//Users/pawndeveloper/workspace/claudecode-skills/sample/java-test-coverage-review/src/main/java/com/example/sample/DiscountCalculator.java:43) | 🔵 | T1,T2,T3 |
| N19 | `return 0`（丸め後） | [43](vscode://file//Users/pawndeveloper/workspace/claudecode-skills/sample/java-test-coverage-review/src/main/java/com/example/sample/DiscountCalculator.java:43) | 🔴 | なし |

## 境界値カバレッジ

| ノードID | 条件 | しきい値 | 境界値テストの有無 | 担保テスト |
|---|---|---|---|---|
| N1 | `itemPrices.isEmpty()` | 要素数0 | なし（`null`は踏むが空リストは未検証） | T4（`null`側のみ） |
| N5 | `price < 0` | 0 | なし | なし（正の値のみ） |
| N10 | `memberRank.equals("GOLD")` | 該当なし（文字列等価比較） | 該当なし（数値境界の概念は適用外） | T2 |
| N17 | `discounted < 0` | 0 | なし（内側の値のみ：3000, 1600, 1500） | なし |

## null・欠損データカバレッジ（引数単位）

| 引数 | null | 正常値（フル） | 一部欠損 |
|---|---|---|---|
| `itemPrices` | ✅ T4 | ✅ T1,T2,T3 | ❌未確認（要素に`null`や負数を含むリスト） |
| `memberRank` | ✅ T1,T3 | ✅ T2（`"GOLD"`） | ❌未確認（`"SILVER"`や未知の文字列を渡すケース） |

`hasCoupon`は`boolean`（プリミティブ型）のためnull許容の対象外。

## 戻り値・例外の最終チェック

| 終端ノードID | 戻り値 / 例外 | 到達するテスト | assertionで確認済みか |
|---|---|---|---|
| N2 | `IllegalArgumentException` | T4 | ✅ `assertThrows`で確認済み |
| N18 | `discounted`（0以上の金額） | T1,T2,T3 | ✅ `assertEquals`で確認済み |
| N19 | `0`（丸め後） | なし | ❌ 到達するテスト自体が存在しない |

## 不足している観点

- **N6/N12/N13/N19（赤・C0未達）**: この4ノードは1件のテストも通過していない。特にN12/N13は「`memberRank`が`"GOLD"`以外の値（例: `"SILVER"`）」を渡すテストが皆無なことが原因で、10%割引ロジック（`discountRate = 10`）が一度も実行されていない。
- **N6（continue分岐）**: `itemPrices`の要素に`null`または負数を含むテストがなく、スキップ処理（N6）が未検証。例えば`Arrays.asList(1000, null, -500, 2000)`のようなケースを追加すべき。
- **N4（ループ、黄）**: 全テストで要素数2（複数回）のみを使っており、「1回」パターン（要素数1のリスト）のテストがない。オフバイワン的な不具合を検出するため、要素数1のケースを追加すべき。
- **N10（黄）**: `"GOLD"`側のtrueは検証済みだが、false側（SILVERや不明な値でN10まで到達するケース）を踏むテストがない。N12/N13の欠損と合わせて、`memberRank = "SILVER"`のテスト追加で同時に解消できる。
- **N1（境界値なし）**: `itemPrices`が`null`のケース（T4）はあるが、空リスト（`Collections.emptyList()`）側の境界値テストがない。`null`と`isEmpty()`は複合条件`||`の別々の部分条件であり、C2観点でも空リストのケースが欠けている。
- **N17（境界値なし・黄）**: 割引後金額が0円未満になり`Math.max`で0円に丸められるケースのテストがない。例えば合計金額が500円未満の状態でクーポンを適用し、結果が0円になることを確認するテストを追加すべき（境界値ちょうど＝丸められる直前の金額も合わせて検証すると望ましい）。
- **`memberRank`の「一部欠損」観点**: 現状`null`／`"GOLD"`しか検証されておらず、`"SILVER"`や想定外の文字列（例: `"PLATINUM"`）を渡した場合の挙動（discountRate=0のまま通過すること）が未確認。
