# Verification log

Replies checked: `agent/baseline_run.md` (baseline) and `agent/run_1.md` (guided). Every check is against a committed file in `outputs/`.

## Claims checked from the guided reply

| # | Claim (quoted from run_1.md) | File and value checked | Verdict |
|---|---|---|---|
| 1 | "Invest next in Biryani, South Indian and Mughlai" | `outputs/part_c_results.txt`: pick_1 = Biryani, pick_2 = South Indian, pick_3 = Mughlai | supported |
| 2 | "Biryani 590.3534 mean_orders, 4.1004 rating, 116 restaurants, score 0.8050" | `outputs/part_b_cuisine_table.csv`: Biryani 116, 590.3534, 4.1004. `outputs/part_c_scores.csv`: score 0.8050 | supported |
| 3 | "Biryani appears in the top three under all four weight sets ... so it is the stable pick" | `outputs/part_c_results.txt`: stable_in_all_four = Biryani, count_stable_in_all_four = 1. Biryani is in top3_demand, top3_quality and top3_headroom | supported |
| 4 | "South Indian and Mughlai drop out under at least one set" | `outputs/part_c_results.txt`: South Indian is absent from top3_quality and top3_headroom. Mughlai is absent from top3_demand and top3_quality | supported |
| 5 | "Mughlai's score is only 0.0263 ahead of fourth-place Desserts (0.2063)" | `outputs/part_c_scores.csv`: Mughlai 0.2326, Desserts 0.2063. 0.2326 - 0.2063 = 0.0263 | supported |
| 6 | "North Indian has the most total orders (97609 from 192 restaurants)" | `outputs/part_b_results.txt`: top_cuisine_by_total_orders = North Indian, top_cuisine_total_orders = 97609. `outputs/part_b_cuisine_table.csv`: 192 restaurants | supported |
| 7 | South Indian and Mughlai `mean_orders` = "not in the grounding pack" | `outputs/part_b_cuisine_table.csv` holds South Indian 442.5410 and Mughlai 332.2267, but `agent/grounding_pack.md` does not list them | supported (the assistant is correct that the pack lacks them, but the values exist in our outputs) |
| 8 | "Why Biryani earns more orders per restaurant is cause unknown" | `docs/part_c_findings.md` (d): correlation is not causation | supported |

## Defects found across the two replies

1. **Guided reply, gap in the grounding pack.** The assistant left `mean_orders` blank for South Indian and Mughlai, writing "not in the grounding pack". The guardrail "no invented numbers" worked, but the pack should have included 442.5410 and 332.2267 (from `outputs/part_b_cuisine_table.csv`). The table in the answer is incomplete because of my pack, not because of the assistant.
2. **Baseline reply, wrong picks for this data.** It recommended Regional Indian, Healthy/high-protein and Mexican. Mexican and Regional Indian are not among the 12 cuisines in our data, and our ranking in `outputs/part_c_scores.csv` puts Biryani, South Indian and Mughlai first. It also treats Biryani as a staple not to invest in, while our score ranks it first.
3. **Baseline reply, numbers from outside our data.** Figures such as "Pahari orders growing 9x", "16 million" Mexican orders and "93 million biryanis" are not in any of our files, so they are unsupported for this decision. It also cites press releases rather than the analysis, and it says nothing about stability under different weights.
4. **Baseline reply, format.** The pasted reply ends with a stray `>>` after "confidence intervals", and source tags such as "swiggy business-standard" sit inside the text. These come from the chat interface and were kept verbatim.

## Baseline versus guided (three sentences)

The grounding pack changed the answer from public-news guesses about cuisines outside our data to the exact picks, scores and stability result in our own outputs, and it added the 0.0263 gap and the "cause unknown" caveat. It did not make the answer complete, because the assistant could only repeat facts I put in the pack, so two `mean_orders` values stayed blank. Before acting, I would still check every number against `outputs/part_c_scores.csv` and `outputs/part_b_cuisine_table.csv`, as the assistant itself advised.
