import streamlit as st
import pandas as pd

from visualizer.dashboard_builder import DashboardBuilder

st.set_page_config(
    page_title="Sales Dashboard",
    layout="wide"
)

# ------------------------------------------------------------
# Load Data
# ------------------------------------------------------------
@st.cache_data
def load_data():
    df = pd.read_csv("sales.csv")
    df["date"] = pd.to_datetime(df["date"])
    return df

df = load_data()
dashboard = DashboardBuilder(df)

st.title("Sales Analytics Dashboard")

# ------------------------------------------------------------
# Preview Table (Top)
# ------------------------------------------------------------
with st.expander("Preview Sales Data"):
    st.dataframe(df.head(20), use_container_width=True)

st.markdown("---")

# ------------------------------------------------------------
# Time Series: Revenue per Store
# ------------------------------------------------------------
st.subheader("Revenue Trend per Store")

df_store = (
    df.groupby(["date", "store_id"])["total_price"]
    .sum()
    .reset_index()
)

import plotly.express as px
fig_store_trend = px.line(
    df_store,
    x="date",
    y="total_price",
    color="store_id",
    title="Revenue Trend per Store",
    markers=True
)
st.plotly_chart(fig_store_trend, use_container_width=True)

st.markdown("---")

# ------------------------------------------------------------
# Bar Chart: Product Category Sales
# ------------------------------------------------------------
st.subheader("Revenue by Product Category")

fig_category = dashboard.category_distribution()
st.plotly_chart(fig_category, use_container_width=True)

st.markdown("---")

# ------------------------------------------------------------
# Pie Chart: Payment Methods
# ------------------------------------------------------------
st.subheader("Payment Method Distribution")

fig_payment = dashboard.payment_method_distribution()
st.plotly_chart(fig_payment, use_container_width=True)

st.markdown("---")

# ------------------------------------------------------------
# Store Ranking by Revenue
# ------------------------------------------------------------
st.subheader("Store Ranking by Total Sales")

store_rank = (
    df.groupby("store_id")["total_price"]
    .sum()
    .reset_index()
    .sort_values(by="total_price", ascending=False)
)

store_rank["Rank"] = range(1, len(store_rank) + 1)
store_rank = store_rank[["Rank", "store_id", "total_price"]]

st.table(store_rank)

st.markdown("---")

# ------------------------------------------------------------
# Optional: Add more visuals later
# ------------------------------------------------------------
st.info("Dashboard loaded successfully. Add more charts whenever you're ready!")
