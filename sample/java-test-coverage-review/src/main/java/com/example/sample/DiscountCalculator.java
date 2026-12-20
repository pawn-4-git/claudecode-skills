package com.example.sample;

import java.util.List;

public class DiscountCalculator {

    /**
     * 購入商品の価格リストと会員ランク・クーポン有無から、割引後の支払金額を計算する。
     *
     * @param itemPrices 購入商品の価格リスト（null や負数の要素は無視する）
     * @param memberRank 会員ランク（"GOLD" / "SILVER" / それ以外 / null 可）
     * @param hasCoupon  クーポン利用の有無（trueの場合、一律500円引き）
     * @return 割引後の支払金額（0円未満にはならない）
     */
    public int calculateDiscountedPrice(List<Integer> itemPrices, String memberRank, boolean hasCoupon) {
        if (itemPrices == null || itemPrices.isEmpty()) {
            throw new IllegalArgumentException("itemPrices must not be empty");
        }

        int total = 0;
        for (Integer price : itemPrices) {
            if (price == null || price < 0) {
                continue;
            }
            total += price;
        }

        int discountRate = 0;
        if (memberRank != null) {
            if (memberRank.equals("GOLD")) {
                discountRate = 20;
            } else if (memberRank.equals("SILVER")) {
                discountRate = 10;
            }
        }

        int discounted = total - (total * discountRate / 100);

        if (hasCoupon) {
            discounted -= 500;
        }

        return Math.max(discounted, 0);
    }
}
