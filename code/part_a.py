import sys
sys.path.insert(0, ".")

import os
import pandas as pd
from helpers import load_csv, drop_exact_duplicates, count_distinct, fmt

RAW_PATH = "data/restaurants_raw.csv"
TIER1 = ["Mumbai", "Delhi", "Bengaluru", "Hyderabad", "Chennai", "Kolkata", "Pune", "Ahmedabad"]
CITY_SYNONYMS = {"bangalore": "Bengaluru", "new delhi": "Delhi", "bombay": "Mumbai",
                 "calcutta": "Kolkata", "madras": "Chennai"}


def clean_city(x):
    s = str(x).strip().lower()
    if s in CITY_SYNONYMS:
        return CITY_SYNONYMS[s]
    return s.title()


def clean_cuisine(x):
    s = str(x).strip().lower().replace("-", " ")
    if s == "fastfood":
        s = "fast food"
    return s.title()


def clean_chain(x):
    s = str(x).strip().lower()
    return 1 if s in ("yes", "y") else 0


def price_tier(p):
    if p < 300:
        return "Budget"
    if p < 600:
        return "Mid"
    if p < 1000:
        return "Premium"
    return "Luxe"


def build_clean():
    """Apply the pinned cleaning rules in order.
    Returns (tier1 DataFrame, results dict, extra dict)."""
    raw = load_csv(RAW_PATH)
    res = {}
    res["raw_rows"] = len(raw)

    # 1. Duplicates (counted before dropping, first occurrence kept, order kept)
    df = drop_exact_duplicates(raw).copy()
    res["duplicate_rows"] = len(raw) - len(df)
    res["rows_after_dedupe"] = len(df)

    # 2. Count the defects (after dedupe, before any replacement)
    res["blank_rating"] = int(df["rating"].isna().sum())
    res["impossible_rating"] = int((df["rating"] > 5).sum())
    res["impossible_price"] = int((df["price_for_two"] > 3000).sum())
    res["negative_orders"] = int((df["monthly_orders"] < 0).sum())
    res["distinct_city_spellings_before"] = count_distinct(df["city"])
    res["distinct_cuisine_spellings_before"] = count_distinct(df["cuisine"])
    extra = {"is_chain_nonstandard": int((~df["is_chain"].isin(["Yes", "No"])).sum())}

    # 3. Standardise text
    df["city"] = df["city"].map(clean_city)
    df["cuisine"] = df["cuisine"].map(clean_cuisine)
    df["is_chain"] = df["is_chain"].map(clean_chain)
    res["distinct_city_after"] = count_distinct(df["city"])
    res["distinct_cuisine_after"] = count_distinct(df["cuisine"])

    # 4. Impossible values -> median of valid values (all cities, computed BEFORE replacing)
    med_rating = float(df.loc[df["rating"] <= 5, "rating"].median())
    med_price = float(df.loc[df["price_for_two"] <= 3000, "price_for_two"].median())
    med_orders = float(df.loc[df["monthly_orders"] >= 0, "monthly_orders"].median())
    res["median_valid_rating"] = med_rating
    res["median_valid_price"] = med_price
    res["median_valid_orders"] = med_orders
    df["rating"] = df["rating"].astype(float)
    df.loc[df["rating"] > 5, "rating"] = med_rating
    df.loc[df["price_for_two"] > 3000, "price_for_two"] = med_price
    df.loc[df["monthly_orders"] < 0, "monthly_orders"] = med_orders

    # 5. Blank ratings -> mean of non-blank ratings (after step 4, before filling)
    mean_rating_obs = float(df["rating"].mean())
    res["mean_rating_observed"] = mean_rating_obs
    df["rating"] = df["rating"].fillna(mean_rating_obs)

    # 6. Scope: Tier-1 only
    in_scope = df["city"].isin(TIER1)
    res["tier1_rows"] = int(in_scope.sum())
    res["tier2_rows_excluded"] = int((~in_scope).sum())
    t1 = df[in_scope].copy()

    # 7. Price tier
    t1["price_tier"] = t1["price_for_two"].map(price_tier)
    res["chain_restaurants"] = int(t1["is_chain"].sum())
    for name in ["Budget", "Mid", "Premium", "Luxe"]:
        res["tier_" + name] = int((t1["price_tier"] == name).sum())
    res["total_monthly_orders"] = int(t1["monthly_orders"].sum())
    res["mean_monthly_orders"] = float(t1["monthly_orders"].mean())
    res["mean_rating_clean"] = float(t1["rating"].mean())
    return t1, res, extra


KEYS = ["raw_rows", "duplicate_rows", "rows_after_dedupe", "blank_rating", "impossible_rating",
        "impossible_price", "negative_orders", "distinct_city_spellings_before",
        "distinct_cuisine_spellings_before", "distinct_city_after", "distinct_cuisine_after",
        "median_valid_rating", "median_valid_price", "median_valid_orders", "mean_rating_observed",
        "tier1_rows", "tier2_rows_excluded", "chain_restaurants", "tier_Budget", "tier_Mid",
        "tier_Premium", "tier_Luxe", "total_monthly_orders", "mean_monthly_orders",
        "mean_rating_clean"]

if __name__ == "__main__":
    os.makedirs("outputs", exist_ok=True)

    # Fingerprint of the raw file
    raw = load_csv(RAW_PATH)
    fp = ["restaurants_raw.csv rows = %d" % len(raw),
          "sum of monthly_orders = %d" % int(raw["monthly_orders"].sum()),
          "sum of price_for_two = %d" % int(raw["price_for_two"].sum())]
    with open("outputs/fingerprint.txt", "w") as f:
        f.write("\n".join(fp) + "\n")
    print("\n".join(fp))

    t1, res, extra = build_clean()
    with open("outputs/part_a_results.txt", "w") as f:
        for k in KEYS:
            f.write("%s = %s\n" % (k, fmt(res[k])))
    # Extra count used only by docs/data_dictionary.md (kept out of the graded results file)
    with open("outputs/part_a_extra.txt", "w") as f:
        for k, v in extra.items():
            f.write("%s = %s\n" % (k, fmt(v)))
    for k in KEYS:
        print("%s = %s" % (k, fmt(res[k])))
    print("is_chain_nonstandard = %d" % extra["is_chain_nonstandard"])
