import pandas as pd
import matplotlib.pyplot as plt

# Load clustered data
df = pd.read_csv("data/kmeans_output.csv")

# Count zones
zone_counts = df["migration_zone"].value_counts()

# Plot
plt.figure()
zone_counts.plot(kind="bar")
plt.title("Migration Zone Distribution")
plt.xlabel("Migration Zone")
plt.ylabel("Number of Regions")
plt.tight_layout()
plt.show()
