# Grounding pack

All data is synthetic. Each fact is copied from the committed output file named beside it.

## 1. Grounding data

| # | Fact | Value | Source file |
|---|---|---|---|
| 1 | Restaurant rows in the raw extract | 1665 | `outputs/part_a_results.txt` (`raw_rows`) |
| 2 | Exact duplicate rows removed | 45 | `outputs/part_a_results.txt` (`duplicate_rows`) |
| 3 | Tier-1 restaurants analysed (after cleaning) | 1257 | `outputs/part_a_results.txt` (`tier1_rows`) |
| 4 | Monthly orders across Tier-1 listings (North Star) | 480255 | `outputs/part_a_results.txt` (`total_monthly_orders`) |
| 5 | Mean orders per Tier-1 restaurant | 382.0644 | `outputs/part_a_results.txt` (`mean_monthly_orders`) |
| 6 | Cuisine first by total orders | North Indian, 97609 orders from 192 restaurants | `outputs/part_b_results.txt` and `outputs/part_b_cuisine_table.csv` |
| 7 | Cuisine first by mean orders per restaurant | Biryani, 590.3534 | `outputs/part_b_results.txt` |
| 8 | Mean orders by price tier | Budget 361.4941, Mid 433.1409, Premium 325.3695, Luxe 172.4222 | `outputs/part_b_results.txt` |
| 9 | Test 1, Premium has fewer orders than Mid | p = 0.0000, reject H0 (yes) | `outputs/part_b_results.txt` (`test1_p_one_tail`, `test1_reject_h0`) |
| 10 | Test 2, Pizza has fewer orders than Mughlai | p = 0.4979, reject H0 (no); not proof the two are equal | `outputs/part_b_results.txt` (`test2_p_one_tail`, `test2_reject_h0`) |
| 11 | Base top three | Biryani 0.8050, South Indian 0.3730, Mughlai 0.2326 | `outputs/part_c_results.txt` and `outputs/part_c_scores.csv` |
| 12 | Fourth place | Desserts 0.2063 | `outputs/part_c_scores.csv` |
| 13 | Top three under `demand` weights | Biryani; North Indian; South Indian | `outputs/part_c_results.txt` (`top3_demand`) |
| 14 | Top three under `quality` weights | Desserts; Bakery; Biryani | `outputs/part_c_results.txt` (`top3_quality`) |
| 15 | Top three under `headroom` weights | Biryani; Mughlai; Bakery | `outputs/part_c_results.txt` (`top3_headroom`) |
| 16 | Picks stable in all four weight sets | Biryani only (count 1) | `outputs/part_c_results.txt` (`stable_in_all_four`) |
| 17 | Cuisine details for the three picks | Biryani: 116 restaurants, mean_rating 4.1004. South Indian: 122 restaurants, mean_rating 4.1838. Mughlai: 75 restaurants, mean_rating 4.2032 | `outputs/part_b_cuisine_table.csv` |
| 18 | Score formula | 0.50 x z_mean_orders + 0.30 x z_mean_rating - 0.20 x z_restaurants | `docs/part_c_findings.md` |

## 2. Decision guidelines

1. **Read a ranking with its gap.** A score gap of 0.0263 between third place (Mughlai) and fourth (Desserts) is small, so third place is not clearly ahead.
2. **A difference counts as real only if the test says so.** Use alpha 0.05. Premium versus Mid is a real difference. Pizza versus Mughlai is not shown, and "not shown" is not the same as "equal".
3. **Total orders favour cuisines with many restaurants.** Compare cuisines on orders per restaurant, not on totals.
4. **Treat a pick that is not in every weight set as conditional.** Only Biryani is stable. South Indian and Mughlai are conditional.
5. **Never recommend on one number alone.** Combine demand, rating, crowding and stability.
6. **Correlation is not causation.** Write "cause unknown" when the data cannot show why.
7. **Data limits.** The data is one monthly snapshot of listings in eight Tier-1 cities. Do not project beyond it.
