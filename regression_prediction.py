import pandas as pd
from sklearn.linear_model import LinearRegression
import numpy as np

# -------- LOAD DATA --------
df = pd.read_csv("data/final_feature_dataset.csv")

# -------- FIX DATE PARSING --------
df["date"] = pd.to_datetime(df["date"], dayfirst=True, errors="coerce")
df = df.dropna(subset=["date"])  # remove invalid dates
df = df.sort_values("date")

# -------- CREATE TIME INDEX --------
df["time_index"] = df["date"].map(pd.Timestamp.toordinal)

# -------- TRAIN REGRESSION MODEL --------
X = df[["time_index"]]
y = df["urban_pressure_index"]

model = LinearRegression()
model.fit(X, y)

# -------- PREDICT FUTURE (NEXT 6 MONTHS) --------
future_dates = pd.date_range(df["date"].max(), periods=6, freq="M")
future_time_index = future_dates.map(pd.Timestamp.toordinal)

future_predictions = model.predict(
    pd.DataFrame(future_time_index, columns=["time_index"])
)

# -------- SAVE RESULTS --------
prediction_df = pd.DataFrame({
    "future_date": future_dates,
    "predicted_urban_pressure": future_predictions
})

prediction_df.to_csv("data/future_predictions.csv", index=False)

print("Future migration pressure prediction completed")
print(prediction_df)
