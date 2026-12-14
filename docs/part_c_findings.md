# Part C findings: recommendation for the category lead

Numbers come from `outputs/part_c_scores.csv`, `outputs/part_c_results.txt` and `outputs/part_b_cuisine_table.csv`.
Score = 0.50 x z_mean_orders + 0.30 x z_mean_rating - 0.20 x z_restaurants, over the 12 cuisines.

## (a) Recommended cuisines

| Rank | Cuisine | mean_orders | mean_rating | restaurants | score |
|---|---|---|---|---|---|
| 1 | Biryani | 590.3534 | 4.1004 | 116 | 0.8050 |
| 2 | South Indian | 442.5410 | 4.1838 | 122 | 0.3730 |
| 3 | Mughlai | 332.2267 | 4.2032 | 75 | 0.2326 |

I recommend more catalog investment in Biryani, South Indian and Mughlai.

## (b) Stability under other weights

| Weight set | Top three |
|---|---|
| demand | Biryani; North Indian; South Indian |
| quality | Desserts; Bakery; Biryani |
| headroom | Biryani; Mughlai; Bakery |

Only Biryani is in the top three of the base ranking and of all three alternative sets (`stable_in_all_four` = Biryani, `count_stable_in_all_four` = 1). South Indian is in the top three under `demand` only. Mughlai is in the top three under `headroom` only. I would commit to Biryani now and treat South Indian and Mughlai as conditional: South Indian is the pick if order volume matters most, Mughlai if headroom matters most, and neither survives a quality-first view.

## (c) Gap between third and fourth

Mughlai scores 0.2326 and Desserts, in fourth place, scores 0.2063. The gap is 0.0263 (0.2326 - 0.2063), small compared with the 0.4320 gap between first and second (0.8050 - 0.3730). A small gap means the third place is not clearly separate from Desserts, which supports treating Mughlai as conditional.

## (d) Caveats

- Correlation, not causation: high orders per restaurant for Biryani does not show that adding Biryani restaurants will raise orders per restaurant. Demand could be driven by something else, such as where Biryani restaurants are located. Cause unknown.
- Limitation of the data: it is a single monthly snapshot of listings, so seasonality, trends and the effect of adding a restaurant on its neighbours' orders cannot be seen.
