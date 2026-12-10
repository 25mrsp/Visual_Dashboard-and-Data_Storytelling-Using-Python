import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Page configuration
st.set_page_config(
    page_title="Retail Sales Dashboard",
    page_icon="📊",
    layout="wide"
)

# Load cleaned dataset
df = pd.read_csv("data/Cleaned_Superstore.csv")

# Convert date column
df["Order Date"] = pd.to_datetime(df["Order Date"])

# Dashboard title
st.title("Retail Sales Dashboard")
st.caption("Sales Performance and Data Storytelling")

st.divider()

# Sidebar filters
st.sidebar.header("Dashboard Filters")

selected_region = st.sidebar.multiselect(
    "Select Region",
    options=sorted(df["Region"].dropna().unique()),
    default=sorted(df["Region"].dropna().unique())
)

selected_category = st.sidebar.multiselect(
    "Select Category",
    options=sorted(df["Category"].dropna().unique()),
    default=sorted(df["Category"].dropna().unique())
)

min_date = df["Order Date"].min().date()
max_date = df["Order Date"].max().date()

selected_dates = st.sidebar.date_input(
    "Select Order Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

# Apply filters
if len(selected_dates) == 2:
    start_date, end_date = selected_dates

    filtered_df = df[
        (df["Region"].isin(selected_region)) &
        (df["Category"].isin(selected_category)) &
        (df["Order Date"].dt.date >= start_date) &
        (df["Order Date"].dt.date <= end_date)
    ]
else:
    filtered_df = df[
        (df["Region"].isin(selected_region)) &
        (df["Category"].isin(selected_category))
    ]

# Calculate KPIs
total_sales = filtered_df["Sales"].sum()
total_profit = filtered_df["Profit"].sum()
total_orders = filtered_df["Order ID"].nunique()
total_quantity = filtered_df["Quantity"].sum()

if total_orders > 0:
    average_order_value = total_sales / total_orders
else:
    average_order_value = 0

# Display KPI cards
st.subheader("Business Performance")

col1, col2, col3, col4, col5 = st.columns(5)

col1.metric("Total Sales", f"${total_sales:,.2f}")
col2.metric("Total Profit", f"${total_profit:,.2f}")
col3.metric("Total Orders", f"{total_orders:,}")
col4.metric("Total Quantity", f"{total_quantity:,.0f}")
col5.metric("Average Order Value", f"${average_order_value:,.2f}")

st.divider()

# Monthly Sales Trend
st.subheader("Monthly Sales Trend")

monthly_sales = (
    filtered_df.groupby(
        filtered_df["Order Date"].dt.to_period("M")
    )["Sales"].sum()
)

fig1, ax1 = plt.subplots(figsize=(12, 4))

ax1.plot(
    monthly_sales.index.astype(str),
    monthly_sales.values,
    marker="o"
)

ax1.set_xlabel("Month")
ax1.set_ylabel("Sales")
ax1.tick_params(axis="x", rotation=45)
ax1.grid(alpha=0.3)

st.pyplot(fig1)
plt.close(fig1)

# Category and Region Analysis
col1, col2 = st.columns(2)

with col1:
    st.subheader("Category-wise Sales")

    category_sales = filtered_df.groupby("Category")["Sales"].sum()

    fig2, ax2 = plt.subplots(figsize=(7, 4))
    ax2.bar(category_sales.index, category_sales.values)
    ax2.set_ylabel("Total Sales")
    ax2.grid(axis="y", alpha=0.3)

    st.pyplot(fig2)
    plt.close(fig2)

with col2:
    st.subheader("Region-wise Sales")

    region_sales = filtered_df.groupby("Region")["Sales"].sum()

    fig3, ax3 = plt.subplots(figsize=(7, 4))
    ax3.pie(
        region_sales.values,
        labels=region_sales.index,
        autopct="%1.1f%%"
    )

    st.pyplot(fig3)
    plt.close(fig3)

# Sales vs Profit
st.subheader("Sales vs Profit Analysis")

fig4, ax4 = plt.subplots(figsize=(10, 5))

ax4.scatter(
    filtered_df["Sales"],
    filtered_df["Profit"],
    alpha=0.5
)

ax4.set_xlabel("Sales")
ax4.set_ylabel("Profit")
ax4.grid(alpha=0.3)

st.pyplot(fig4)
plt.close(fig4)

# Correlation Heatmap
st.subheader("Correlation Analysis")

numeric_data = filtered_df[
    ["Sales", "Quantity", "Discount", "Profit"]
]

correlation = numeric_data.corr()

fig5, ax5 = plt.subplots(figsize=(8, 5))

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    fmt=".2f",
    ax=ax5
)

st.pyplot(fig5)
plt.close(fig5)

# Top 10 Products
st.subheader("Top 10 Products by Sales")

top_products = (
    filtered_df.groupby("Product Name")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

fig6, ax6 = plt.subplots(figsize=(10, 5))

ax6.barh(
    top_products.index[::-1],
    top_products.values[::-1]
)

ax6.set_xlabel("Total Sales")

st.pyplot(fig6)
plt.close(fig6)

# Display filtered data
with st.expander("View Sales Dataset"):
    st.dataframe(filtered_df, use_container_width=True)

# Footer
st.divider()
st.caption("Retail Sales Analysis | Python Data Analytics Project")
