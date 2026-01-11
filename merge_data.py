import pandas as pd

# -------- LOAD AGGREGATED DATA --------
enrol = pd.read_csv("data/enrolment_agg.csv")
demo = pd.read_csv("data/demographic_agg.csv")
bio = pd.read_csv("data/biometric_agg.csv")

# -------- MERGE STEP 1: ENROL + DEMOGRAPHIC --------
merged = pd.merge(
    enrol,
    demo,
    on=["date", "state", "district", "pincode"],
    how="left"
)

# -------- MERGE STEP 2: ADD BIOMETRIC --------
merged = pd.merge(
    merged,
    bio,
    on=["date", "state", "district", "pincode"],
    how="left"
)

# -------- HANDLE MISSING VALUES --------
merged.fillna(0, inplace=True)

# -------- SAVE MASTER DATA --------
merged.to_csv("data/master_dataset.csv", index=False)

print("Master dataset created successfully")
