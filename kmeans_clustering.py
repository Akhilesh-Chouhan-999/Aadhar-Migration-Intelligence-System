import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

# -------- LOAD ML DATA --------
df = pd.read_csv("data/ml_ready.csv")

# -------- SCALE FEATURES --------
scaler = StandardScaler()
scaled_data = scaler.fit_transform(df)

# -------- K-MEANS MODEL --------
kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
clusters = kmeans.fit_predict(scaled_data)

# -------- ADD CLUSTER LABELS --------
df["migration_cluster"] = clusters

# -------- MAP CLUSTERS TO MEANINGFUL LABELS --------
cluster_means = df.groupby("migration_cluster")["urban_pressure_index"].mean()
cluster_order = cluster_means.sort_values().index.tolist()

cluster_mapping = {
    cluster_order[0]: "Stable Zone",
    cluster_order[1]: "Medium Migration Zone",
    cluster_order[2]: "High Migration Zone"
}

df["migration_zone"] = df["migration_cluster"].map(cluster_mapping)

# -------- SAVE OUTPUT --------
df.to_csv("data/kmeans_output.csv", index=False)

print("K-Means clustering completed successfully")
print(cluster_means)
