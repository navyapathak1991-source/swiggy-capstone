# Part B findings

Numbers come from `outputs/part_b_results.txt` and the three `outputs/part_b_*_table.csv` files. All cities are the 8 Tier-1 cities (1257 restaurants).

## (a) Cuisine leaders

North Indian is first by total orders (`top_cuisine_total_orders` = 97609, from 192 restaurants). Biryani is first by mean orders per restaurant (`top_cuisine_mean_orders` = 590.3534, from 116 restaurants). The two differ because a total is the mean multiplied by the number of restaurants: North Indian has 192 restaurants at a mean of 508.3802, while Biryani has 116 restaurants at a higher mean, so North Indian wins on size of listing base and Biryani wins on demand per restaurant.

## (b) Price tier and best cell

The Mid tier leads on mean orders (`top_price_tier_by_mean_orders` = Mid). The means are Budget 361.4941, Mid 433.1409, Premium 325.3695 and Luxe 172.4222. Of the 26 cuisine-and-price cells with at least 10 restaurants (`cells_with_10_or_more`), the best is Biryani | Mid (`best_cell`) with a mean of 627.2469 orders across 81 restaurants.

## (c) Test 1: Premium versus Mid

- H0: mean monthly orders of Premium restaurants is greater than or equal to that of Mid restaurants.
- H1: mean monthly orders of Premium restaurants is lower than that of Mid restaurants.
- Alpha = 0.05, one-tailed Welch test.
- Premium mean 325.3695 (`test1_mean_a`), Mid mean 433.1409 (`test1_mean_b`), t = -6.6342, df = 414.6393, p = 0.0000 (`test1_p_one_tail`, printed to 4 decimals, so below 0.00005).
- Decision: reject H0 (`test1_reject_h0` = yes). The claim that premium restaurants are where the volume is does not hold. Premium restaurants receive 107.7714 fewer orders on average (433.1409 - 325.3695).
- A Type I error here would mean concluding that Premium restaurants get fewer orders than Mid ones when they do not. The category team would then shift onboarding effort away from Premium restaurants for no real reason.

## (d) Test 2: Pizza versus Mughlai

- Decision: fail to reject H0 (`test2_reject_h0` = no). Pizza mean 332.1134 and Mughlai mean 332.2267, t = -0.0053, df = 159.8311, p = 0.4979.
- Failing to reject H0 is not proof that Pizza does at least as well as Mughlai, and it is not proof that the two are equal. It only says this sample did not show Pizza to be lower. The test was one-tailed, so it could not detect Pizza being higher, and a real small gap could be hidden by the spread of orders across restaurants.
- A Type II error here would mean missing a real difference, for example treating Pizza and Mughlai as interchangeable in featuring decisions when one of them actually draws more orders.

## (e) Lurking variable

City size could explain the price-tier pattern without price causing it: the data shows correlation, not causation, and Premium listings may sit in smaller or differently demanding cities or neighbourhoods that also have fewer orders.
