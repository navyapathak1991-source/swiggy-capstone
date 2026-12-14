import sys
sys.path.insert(0, ".")
sys.path.insert(0, "code")

import os
import pandas as pd
from helpers import fmt
from part_a import build_clean
from part_b import build_tables

WEIGHT_SETS = {
    "base": (0.50, 0.30, -0.20),
    "demand": (0.70, 0.20, -0.10),
    "quality": (0.30, 0.50, -0.20),
    "headroom": (0.40, 0.20, -0.40),
}


def zscores(cuisine):
    """z-score the three columns across the 12 cuisines (pandas std, ddof=1)."""
    z = pd.DataFrame(index=cuisine.index)
    for src, dst in [("mean_orders", "z_mean_orders"), ("mean_rating", "z_mean_rating"),
                     ("restaurants", "z_restaurants")]:
        z[dst] = (cuisine[src] - cuisine[src].mean()) / cuisine[src].std()
    return z


def score(z, w):
    return w[0] * z["z_mean_orders"] + w[1] * z["z_mean_rating"] + w[2] * z["z_restaurants"]


if __name__ == "__main__":
    os.makedirs("outputs", exist_ok=True)
    t1, _, _ = build_clean()
    cuisine, _, _ = build_tables(t1)
    z = zscores(cuisine)
    z["score"] = score(z, WEIGHT_SETS["base"])
    z = z.sort_values(by="score", ascending=False)
    z.to_csv("outputs/part_c_scores.csv", index_label="cuisine", float_format="%.4f")

    picks = list(z.index[:3])
    tops = {}
    for name in ["demand", "quality", "headroom"]:
        s = score(z, WEIGHT_SETS[name]).sort_values(ascending=False)
        tops[name] = list(s.index[:3])

    stable = [p for p in picks if all(p in tops[n] for n in tops)]

    res = {
        "pick_1": picks[0], "pick_2": picks[1], "pick_3": picks[2],
        "pick_1_score": float(z["score"].iloc[0]),
        "pick_2_score": float(z["score"].iloc[1]),
        "pick_3_score": float(z["score"].iloc[2]),
        "top3_demand": "; ".join(tops["demand"]),
        "top3_quality": "; ".join(tops["quality"]),
        "top3_headroom": "; ".join(tops["headroom"]),
        "stable_in_all_four": "; ".join(stable) if stable else "none",
        "count_stable_in_all_four": len(stable),
    }
    keys = ["pick_1", "pick_2", "pick_3", "pick_1_score", "pick_2_score", "pick_3_score",
            "top3_demand", "top3_quality", "top3_headroom", "stable_in_all_four",
            "count_stable_in_all_four"]
    with open("outputs/part_c_results.txt", "w") as f:
        for k in keys:
            f.write("%s = %s\n" % (k, fmt(res[k])))
    for k in keys:
        print("%s = %s" % (k, fmt(res[k])))
