import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/future_predictions.csv")

plt.figure()
plt.plot(df["future_date"], df["predicted_urban_pressure"])
plt.title("Predicted Future Migration Pressure")
plt.xlabel("Date")
plt.ylabel("Urban Pressure Index")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
