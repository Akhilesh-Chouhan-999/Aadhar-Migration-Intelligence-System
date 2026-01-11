import streamlit as st
import pandas as pd

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Aadhaar Migration Intelligence System (AMIS)",
    layout="wide"
)

# ---------------- TITLE ----------------
st.title("📊 Aadhaar Migration Intelligence System (AMIS)")
st.caption("UIDAI-based Migration Analysis & Infrastructure Planning")

# ---------------- LOAD DATA ----------------
@st.cache_data
def load_data():
    kmeans_df = pd.read_csv("data/kmeans_output.csv")
    future_df = pd.read_csv("data/future_predictions.csv")
    infra_df = pd.read_csv("data/infrastructure_requirements.csv")
    return kmeans_df, future_df, infra_df

kmeans_df, future_df, infra_df = load_data()

# ---------------- SIDEBAR ----------------
st.sidebar.header("ℹ️ Scope")
st.sidebar.info("Nationwide migration analysis (PIN-level, aggregated)")

# ===================== SECTION 1 =====================
# 🔍 KEY INSIGHTS
st.subheader("🧠 Key Insights")
st.success(
    "• Migration is highly concentrated in a small number of urban hotspots\n"
    "• Majority of regions remain stable with no nationwide surge\n"
    "• Adult (18+) Aadhaar activity is the strongest migration signal\n"
    "• Targeted infrastructure planning is more effective than uniform expansion"
)

# ===================== SECTION 2 =====================
# 📍 MIGRATION ZONE DISTRIBUTION
st.subheader("🗺️ Migration Zone Distribution")

zone_counts = kmeans_df["migration_zone"].value_counts()
st.bar_chart(zone_counts)

col1, col2, col3 = st.columns(3)
col1.metric("🟢 Stable Zones", int(zone_counts.get("Stable Zone", 0)))
col2.metric("🟠 Medium Migration Zones", int(zone_counts.get("Medium Migration Zone", 0)))
col3.metric("🔴 High Migration Zones", int(zone_counts.get("High Migration Zone", 0)))

# ===================== SECTION 3 =====================
# 🔥 HIGH MIGRATION HOTSPOTS
st.subheader("🔥 High Migration Hotspots")

high_migration_count = (kmeans_df["migration_zone"] == "High Migration Zone").sum()

st.metric(
    label="🚨 High Migration Regions Identified",
    value=high_migration_count
)

st.warning(
    "Although national migration pressure is stable, these regions "
    "require priority infrastructure planning."
)

# ===================== SECTION 4 =====================
# 📋 TOP HOTSPOTS TABLE
st.subheader("📌 Top 5 Migration Hotspots (By Urban Pressure)")

top_hotspots = kmeans_df.sort_values(
    "urban_pressure_index", ascending=False
).head(5)

st.dataframe(top_hotspots, use_container_width=True)

# ===================== SECTION 5 =====================
# 📈 FUTURE MIGRATION PRESSURE
st.subheader("📈 Future Migration Pressure (Forecast)")

future_df["future_date"] = pd.to_datetime(future_df["future_date"])
st.line_chart(
    future_df.set_index("future_date")["predicted_urban_pressure"]
)

st.info(
    "Negative or near-zero values indicate stabilization. "
    "Infrastructure planning uses clipped, non-negative values."
)

# ===================== SECTION 6 =====================
# 🏗️ INFRASTRUCTURE REQUIREMENTS
st.subheader("🏗️ Infrastructure Requirement Estimation")

infra_df["future_date"] = pd.to_datetime(infra_df["future_date"])
infra_plot_df = infra_df.set_index("future_date")[
    ["aadhaar_centers_needed", "hospitals_needed", "schools_needed"]
]

st.line_chart(infra_plot_df)

# ===================== SECTION 7 =====================
# 🏛️ POLICY RECOMMENDATION
st.subheader("🏛️ Policy Recommendation")

st.info(
    "• Prioritize Aadhaar centers, hospitals, and schools in High Migration Zones\n"
    "• Avoid uniform infrastructure expansion across Stable Zones\n"
    "• Use Aadhaar-based indicators for continuous migration monitoring"
)

# ---------------- FOOTER ----------------
st.markdown("---")
st.caption(
    "Built using UIDAI aggregated data | Explainable ML | Hackathon Prototype"
)
