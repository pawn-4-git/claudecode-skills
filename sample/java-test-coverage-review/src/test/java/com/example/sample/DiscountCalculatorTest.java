package com.example.sample;

import org.junit.jupiter.api.Test;

import java.util.Arrays;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertThrows;

class DiscountCalculatorTest {

    private final DiscountCalculator calculator = new DiscountCalculator();

    @Test
    void 会員ランクなしクーポンなしの場合は割引なしで合計金額を返す() {
        int result = calculator.calculateDiscountedPrice(Arrays.asList(1000, 2000), null, false);
        assertEquals(3000, result);
    }

    @Test
    void GOLD会員は20パーセント割引される() {
        int result = calculator.calculateDiscountedPrice(Arrays.asList(1000, 1000), "GOLD", false);
        assertEquals(1600, result);
    }

    @Test
    void クーポン利用時は一律500円引きされる() {
        int result = calculator.calculateDiscountedPrice(Arrays.asList(1000, 1000), null, true);
        assertEquals(1500, result);
    }

    @Test
    void itemPricesがnullの場合は例外をスローする() {
        assertThrows(IllegalArgumentException.class,
                () -> calculator.calculateDiscountedPrice(null, "GOLD", false));
    }

    // NOTE(サンプル・意図的な欠損): 以下のケースのテストが未実装
    //  - memberRank = "SILVER"（10%割引の分岐）
    //  - itemPrices が空リスト（isEmpty()側の分岐）
    //  - itemPrices にnullや負数の要素が混在する場合（ループ内のcontinue分岐）
    //  - 割引後の金額がマイナスになり0円に丸められる境界値ケース
}
