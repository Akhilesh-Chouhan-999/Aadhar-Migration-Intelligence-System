import pandas as pd

# -------- LOAD DATA --------
enrol = pd.read_csv("data/enrolment_full.csv")
demo = pd.read_csv("data/demographic_full.csv")
bio = pd.read_csv("data/biometric_full.csv")

# -------- ENROLMENT AGGREGATION --------
enrol_agg = enrol.groupby(
    ["date", "state", "district", "pincode"], as_index=False
).agg({
    "enrol_0_5": "sum",
    "enrol_5_17": "sum",
    "enrol_18_plus": "sum"
})

# -------- DEMOGRAPHIC AGGREGATION --------
demo_agg = demo.groupby(
    ["date", "state", "district", "pincode"], as_index=False
).agg({
    "demo_5_17": "sum",
    "demo_18_plus": "sum"
})

# -------- BIOMETRIC AGGREGATION --------
bio_agg = bio.groupby(
    ["date", "state", "district", "pincode"], as_index=False
).agg({
    "bio_5_17": "sum",
    "bio_18_plus": "sum"
})

# -------- SAVE OUTPUTS --------
enrol_agg.to_csv("data/enrolment_agg.csv", index=False)
demo_agg.to_csv("data/demographic_agg.csv", index=False)
bio_agg.to_csv("data/biometric_agg.csv", index=False)

print("Aggregation completed successfully")
