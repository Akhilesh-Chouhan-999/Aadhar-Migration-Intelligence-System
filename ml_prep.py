import pandas as pd

# Load feature dataset
df = pd.read_csv("data/final_feature_dataset.csv")

# Select ML features
ml_df = df[[
    "urban_pressure_index",
    "adult_migration_score",
    "child_stability_score"
]]

# Drop rows with zero activity (optional but helpful)
ml_df = ml_df[(ml_df.sum(axis=1) > 0)]

# Save ML-ready data
ml_df.to_csv("data/ml_ready.csv", index=False)

print("ML data preparation completed")
