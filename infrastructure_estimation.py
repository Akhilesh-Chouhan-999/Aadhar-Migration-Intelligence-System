import pandas as pd

# -------- LOAD FUTURE PREDICTIONS --------
pred = pd.read_csv("data/future_predictions.csv")

# -------- CLEAN NEGATIVE VALUES --------
pred["predicted_urban_pressure"] = pred["predicted_urban_pressure"].clip(lower=0)

# -------- ASSUMPTIONS (EXPLAINABLE) --------
AADHAAR_CENTER_CAPACITY = 1000   # people per month
HOSPITAL_CAPACITY = 5000
SCHOOL_CAPACITY = 2000

# -------- ESTIMATE REQUIREMENTS --------
pred["aadhaar_centers_needed"] = (
    pred["predicted_urban_pressure"] / AADHAAR_CENTER_CAPACITY
).round().astype(int)

pred["hospitals_needed"] = (
    pred["predicted_urban_pressure"] / HOSPITAL_CAPACITY
).round().astype(int)

pred["schools_needed"] = (
    pred["predicted_urban_pressure"] / SCHOOL_CAPACITY
).round().astype(int)

# -------- SAVE OUTPUT --------
pred.to_csv("data/infrastructure_requirements.csv", index=False)

print("Infrastructure estimation completed")
print(pred)
