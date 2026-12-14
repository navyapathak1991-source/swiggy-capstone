# Chart specification

Three charts carry the decision. None is drawn or submitted. Values are copied from `outputs/`.

## Chart 1: Which cuisines earn the most per restaurant?

- **Question:** Which cuisines have the highest orders per restaurant, and how do they compare with total orders?
- **Type and rule:** Horizontal bar chart, sorted descending. Rule: comparison across categories.
- **Axes:** Y axis: cuisine (12 categories). X axis: mean monthly orders per restaurant, in orders.
- **Baseline:** Zero. Bar length encodes value, so a non-zero baseline would exaggerate differences and push the lie factor above 1.
- **Colour:** One hue (blue) for all bars, with the three recommended cuisines in a darker saturation of the same hue. Colour-blind-friendly, no rainbow.
- **Table of values** (`outputs/part_b_cuisine_table.csv`):

| cuisine | restaurants | mean_orders |
|---|---|---|
| Biryani | 116 | 590.3534 |
| North Indian | 192 | 508.3802 |
| Fast Food | 155 | 465.7677 |
| South Indian | 122 | 442.5410 |
| Chinese | 141 | 380.2979 |
| Mughlai | 75 | 332.2267 |
| Pizza | 97 | 332.1134 |
| Street Food | 72 | 282.4583 |
| Bakery | 70 | 242.1571 |
| Desserts | 96 | 219.3750 |
| Continental | 65 | 160.9846 |
| Healthy Bowls | 56 | 150.2679 |

## Chart 2: Which price tier sells most?

- **Question:** Is the premium tier where the volume is?
- **Type and rule:** Vertical bar chart, four bars ordered Budget, Mid, Premium, Luxe (ordered categories). Rule: comparison.
- **Axes:** X axis: price tier (Budget below INR 300, Mid INR 300 to 599, Premium INR 600 to 999, Luxe INR 1000 or more). Y axis: mean monthly orders per restaurant, in orders.
- **Baseline:** Zero, for the same reason as Chart 1. A truncated axis would make the Mid-versus-Premium gap look larger than the 107.7714 orders it is.
- **Colour:** Saturation for ordered magnitude: a single hue that gets darker as the price tier rises. Colour-blind-friendly, no rainbow.
- **Table of values** (`outputs/part_b_tier_table.csv`):

| price_tier | restaurants | mean_orders |
|---|---|---|
| Budget | 427 | 361.4941 |
| Mid | 582 | 433.1409 |
| Premium | 203 | 325.3695 |
| Luxe | 45 | 172.4222 |

## Chart 3: How do the 12 cuisines score, and which picks are stable?

- **Question:** Which three cuisines score highest, and how far ahead are they of the rest?
- **Type and rule:** Horizontal bar chart of the base score, sorted descending, with the stability result shown as a label. Rule: comparison.
- **Axes:** Y axis: cuisine. X axis: investment score (z-score units, no unit). The axis crosses zero because scores are negative for some cuisines.
- **Baseline:** Zero, which is also the average cuisine. Bars to the left of zero are below average. Starting elsewhere would misstate which cuisines are above average.
- **Colour:** Hue for category: teal for the stable pick (Biryani), amber for conditional picks (South Indian, Mughlai) and grey for the rest. Colour-blind-friendly, no rainbow.
- **Table of values** (`outputs/part_c_scores.csv`, `outputs/part_c_results.txt`):

| cuisine | score | status |
|---|---|---|
| Biryani | 0.8050 | stable in all four weight sets |
| South Indian | 0.3730 | conditional |
| Mughlai | 0.2326 | conditional |
| Desserts | 0.2063 | not a pick |
| Bakery | 0.1634 | not a pick |
| North Indian | 0.0914 | not a pick |
| Pizza | -0.1612 | not a pick |
| Healthy Bowls | -0.2448 | not a pick |
| Fast Food | -0.2628 | not a pick |
| Street Food | -0.2928 | not a pick |
| Chinese | -0.3842 | not a pick |
| Continental | -0.5259 | not a pick |

## Dashboard layout

The three charts sit in a tiled layout (no overlap), with Chart 3 on the left because it carries the decision, and Charts 1 and 2 stacked on the right as the evidence. Chart 3 acts as the filter for the others: selecting a cuisine bar highlights that cuisine in Chart 1 and recalculates Chart 2 for that cuisine only. The reader also gets one filter: a weight-set selector (base, demand, quality, headroom) that reorders Chart 3 and updates the stability labels, so the reader can see how far the answer depends on the weights.
