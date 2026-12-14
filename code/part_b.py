import sys
sys.path.insert(0, ".")
sys.path.insert(0, "code")

import os
import pandas as pd
from helpers import welch_test, fmt
from part_a import build_clean


def build_tables(t1):
    """Cuisine, price-tier and cuisine|tier cell tables from the cleaned Tier-1 table."""
    g = t1.groupby("cuisine")["monthly_orders"]
    cuisine = pd.DataFrame({
        "restaurants": g.count(),
        "total_orders": g.sum(),
        "mean_orders": g.mean(),
        "mean_rating": t1.groupby("cuisine")["rating"].mean(),
    }).sort_values(by="total_orders", ascending=False)

    g = t1.groupby("price_tier")["monthly_orders"]
    tier = pd.DataFrame({
        "restaurants": g.count(),
        "total_orders": g.sum(),
        "mean_orders": g.mean(),
    }).sort_values(by="mean_orders", ascending=False)

    t1 = t1.copy()
    t1["cell"] = t1["cuisine"] + " | " + t1["price_tier"]
    g = t1.groupby("cell")["monthly_orders"]
    cell = pd.DataFrame({
        "restaurants": g.count(),
        "mean_orders": g.mean(),
    })
    cell = cell[cell["restaurants"] >= 10].sort_values(by="mean_orders", ascending=False)
    return cuisine, tier, cell


if __name__ == "__main__":
    os.makedirs("outputs", exist_ok=True)
    t1, _, _ = build_clean()
    cuisine, tier, cell = build_tables(t1)

    cuisine.to_csv("outputs/part_b_cuisine_table.csv", index_label="cuisine", float_format="%.4f")
    tier.to_csv("outputs/part_b_tier_table.csv", index_label="price_tier", float_format="%.4f")
    cell.to_csv("outputs/part_b_cell_table.csv", index_label="cell", float_format="%.4f")

    by_mean = cuisine.sort_values(by="mean_orders", ascending=False)
    res = {}
    res["top_cuisine_by_total_orders"] = cuisine.index[0]
    res["top_cuisine_total_orders"] = int(cuisine["total_orders"].iloc[0])
    res["top_cuisine_by_mean_orders"] = by_mean.index[0]
    res["top_cuisine_mean_orders"] = float(by_mean["mean_orders"].iloc[0])
    res["top_price_tier_by_mean_orders"] = tier.index[0]
    for name in ["Budget", "Mid", "Premium", "Luxe"]:
        res["mean_orders_" + name] = float(tier.loc[name, "mean_orders"])
    res["cells_with_10_or_more"] = len(cell)
    res["best_cell"] = cell.index[0]
    res["best_cell_mean_orders"] = float(cell["mean_orders"].iloc[0])

    # Test 1: Premium (a) vs Mid (b)
    a = t1.loc[t1["price_tier"] == "Premium", "monthly_orders"]
    b = t1.loc[t1["price_tier"] == "Mid", "monthly_orders"]
    for n, (a, b) in {1: (a, b),
                      2: (t1.loc[t1["cuisine"] == "Pizza", "monthly_orders"],
                          t1.loc[t1["cuisine"] == "Mughlai", "monthly_orders"])}.items():
        ma, mb, t, dof, p = welch_test(a, b)
        res["test%d_mean_a" % n] = float(ma)
        res["test%d_mean_b" % n] = float(mb)
        res["test%d_t" % n] = float(t)
        res["test%d_df" % n] = float(dof)
        res["test%d_p_one_tail" % n] = float(p)
        res["test%d_reject_h0" % n] = bool(p < 0.05)

    keys = ["top_cuisine_by_total_orders", "top_cuisine_total_orders", "top_cuisine_by_mean_orders",
            "top_cuisine_mean_orders", "top_price_tier_by_mean_orders", "mean_orders_Budget",
            "mean_orders_Mid", "mean_orders_Premium", "mean_orders_Luxe", "cells_with_10_or_more",
            "best_cell", "best_cell_mean_orders",
            "test1_mean_a", "test1_mean_b", "test1_t", "test1_df", "test1_p_one_tail", "test1_reject_h0",
            "test2_mean_a", "test2_mean_b", "test2_t", "test2_df", "test2_p_one_tail", "test2_reject_h0"]
    with open("outputs/part_b_results.txt", "w") as f:
        for k in keys:
            f.write("%s = %s\n" % (k, fmt(res[k])))
    for k in keys:
        print("%s = %s" % (k, fmt(res[k])))
