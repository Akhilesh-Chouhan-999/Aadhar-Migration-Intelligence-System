import pandas as pd

# -------- LOAD MASTER DATA --------
df = pd.read_csv("data/master_dataset.csv")

# -------- FEATURE 1: ADULT MIGRATION SCORE --------
df["adult_migration_score"] = (
    df["enrol_18_plus"] +
    df["demo_18_plus"] +
    df["bio_18_plus"]
)

# -------- FEATURE 2: CHILD STABILITY SCORE --------
df["child_stability_score"] = (
    df["enrol_0_5"] +
    df["enrol_5_17"]
)

# -------- FEATURE 3: URBAN PRESSURE INDEX --------
df["urban_pressure_index"] = (
    0.5 * df["enrol_18_plus"] +
    0.3 * df["demo_18_plus"] +
    0.2 * df["bio_18_plus"]
)

# -------- SAVE FINAL FEATURE DATA --------
df.to_csv("data/final_feature_dataset.csv", index=False)

print("Feature engineering completed successfully")
