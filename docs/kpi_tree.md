# KPI tree: monthly orders across Tier-1 listings

All values come from `outputs/part_a_results.txt` and `outputs/part_b_results.txt`.

## North Star

**Monthly orders across Tier-1 listings** (`total_monthly_orders`) = **480255**
Owner: Head of Category.

## How the North Star is built

North Star = listed restaurants x average orders per restaurant
= `tier1_rows` x `mean_monthly_orders`
= 1257 x 382.0644 = 480254.95, which rounds to 480255. The only difference from the printed North Star is the 4-decimal rounding of `mean_monthly_orders`.

## Influencing metrics

| Metric | Formula / column | Value | How it moves the North Star | Owner |
|---|---|---|---|---|
| Listed Tier-1 restaurants | `tier1_rows` | 1257 | Each added listing adds its own orders, so more listings raise the total if the new ones sell at a normal rate. | Restaurant Onboarding Lead |
| Average orders per restaurant | `mean_monthly_orders` | 382.0644 | A higher average multiplies across all 1257 listings, so it moves the total directly. | Demand and Growth Manager |
| Mid-tier restaurants | `tier_Mid` | 582 | The Mid tier has the highest average orders (`mean_orders_Mid` = 433.1409), so a larger Mid share lifts the average. | Pricing and Assortment Manager |
| Share of Premium and Luxe listings | (`tier_Premium` + `tier_Luxe`) / `tier1_rows` = (203 + 45) / 1257 | 0.1973 | These tiers average fewer orders (`mean_orders_Premium` = 325.3695, `mean_orders_Luxe` = 172.4222), so a larger share pulls the average down. | Pricing and Assortment Manager |

Owners are one role per metric. The Pricing and Assortment Manager owns two rows because both depend on the same decision (which price tiers are onboarded).

## Guardrails

| Guardrail | Formula | Current value | How pushing the North Star could damage it | Owner |
|---|---|---|---|---|
| Average rating | `mean_rating_clean` | 4.0872 | Onboarding many restaurants quickly can admit low-rated ones and pull the average down. | Quality and Trust Lead |
| Chain share | `chain_restaurants` / `tier1_rows` = 245 / 1257 | 0.1949 | Chains have templates and onboard fast, so chasing listing volume can crowd out independent restaurants. | Partnerships Manager |
| Blank-rating share | `blank_rating` / `rows_after_dedupe` = 109 / 1620 | 0.0673 | Fast onboarding skips rating collection, so more listings arrive without a rating. | Data Quality Owner |

## Type of tree

This tree is descriptive: it says what happened in one monthly snapshot of listings. Part C adds a prescriptive step, because it scores the 12 cuisines and names the three that should get more catalog investment.
