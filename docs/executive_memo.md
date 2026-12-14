# Memo: which three cuisines should get more catalog investment

**To:** Swiggy category lead

## Problem

The category team must decide where to onboard new restaurants. Across the eight Tier-1 cities, 1257 listings generate 480255 orders a month. Total orders favour cuisines that simply have many restaurants, so they are a poor guide to where extra listings would do well.

## Challenge

The raw extract had 45 duplicate rows, 109 blank ratings, 24 spellings of 12 cities and 21 spellings of 12 cuisines, so every figure here comes from a cleaned table. The statistical caution is that a score depends on its weights and a test that finds no difference does not prove equality. Pizza versus Mughlai gave p = 0.4979, which shows no gap but does not show the two are equal.

## Resolution

I score each cuisine on orders per restaurant, rating and crowding. I recommend Biryani (score 0.8050), South Indian (0.3730) and Mughlai (0.2326). Biryani averages 590.3534 orders per restaurant against 382.0644 for all Tier-1 restaurants. Mid-priced restaurants average 433.1409 orders and Premium ones 325.3695, so the premium-volume claim fails the test (p = 0.0000).

Only Biryani stays in the top three under all four weight sets. South Indian and Mughlai are conditional. Mughlai leads fourth-placed Desserts by only 0.0263. The caveat that could change this is that the data is one month of listings, and why Biryani sells more is cause unknown.

**Next step:** the Category Analytics Manager re-runs the scoring on three months of listings and reports back by 31 January 2027. Until then, invest in Biryani and pilot South Indian and Mughlai.
