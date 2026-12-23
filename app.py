from pathlib import Path
import sqlite3

import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt
import seaborn as sns


BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
BI_DIR = BASE_DIR / "outputs" / "bi_ready"
CHART_DIR = BASE_DIR / "outputs" / "charts"

st.set_page_config(
    page_title="E-Commerce Analytics",
    page_icon="E",
    layout="wide",
)

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Instrument+Serif:ital@0;1&display=swap');
    :root {
        --ink: #20231f;
        --muted: #777a70;
        --paper: #f6f3ea;
        --card: #fffdf7;
        --line: #dcd8ca;
        --brand: #2549d7;
        --coral: #ef6a52;
        --sage: #718b72;
    }
    .stApp {
        background: var(--paper);
        color: var(--ink);
        font-family: "DM Sans", sans-serif;
    }
    [data-testid="stHeader"] {
        background: transparent;
    }
    [data-testid="stSidebar"] {
        background: var(--ink);
        border-right: 0;
    }
    [data-testid="stSidebar"] * {
        color: #f9fafb;
    }
    [data-testid="stSidebar"] hr {
        border-color: #3d4138;
    }
    .block-container {
        max-width: 1440px;
        padding-top: 2.2rem;
        padding-bottom: 3rem;
    }
    h1, h2, h3 {
        color: var(--ink);
        font-family: "Instrument Serif", Georgia, serif;
        letter-spacing: -0.025em;
        font-weight: 400;
    }
    .hero {
        display: flex;
        align-items: flex-end;
        justify-content: space-between;
        margin-bottom: 1.35rem;
    }
    .eyebrow {
        color: var(--brand);
        font-size: 0.78rem;
        font-weight: 800;
        letter-spacing: 0.16em;
        text-transform: uppercase;
        margin-bottom: 0.35rem;
    }
    .hero h1 {
        font-size: 3.4rem;
        line-height: 0.95;
        margin: 0;
    }
    .hero p {
        color: var(--muted);
        margin: 0.35rem 0 0;
    }
    .kpi-grid {
        display: grid;
        grid-template-columns: repeat(4, 1fr);
        gap: 1rem;
        margin-bottom: 1.2rem;
    }
    .kpi-card {
        background: var(--card);
        border: 1px solid var(--line);
        border-radius: 3px;
        padding: 1.25rem 1.35rem 1.1rem;
        box-shadow: 5px 5px 0 rgba(32, 35, 31, 0.055);
        min-height: 124px;
        position: relative;
    }
    .kpi-card:before {
        content: "";
        position: absolute;
        left: 1.35rem;
        top: 0;
        width: 38px;
        height: 3px;
        background: var(--coral);
    }
    .kpi-label {
        color: var(--muted);
        font-size: 0.78rem;
        font-weight: 750;
        text-transform: uppercase;
        letter-spacing: 0.055em;
    }
    .kpi-value {
        color: var(--ink);
        font-family: "Instrument Serif", Georgia, serif;
        font-size: 2.15rem;
        line-height: 1;
        font-weight: 400;
        margin-top: 0.55rem;
        white-space: nowrap;
    }
    .kpi-sub {
        color: var(--sage);
        font-size: 0.78rem;
        margin-top: 0.25rem;
    }
    [data-testid="stTabs"] {
        background: var(--card);
        border: 1px solid var(--line);
        border-radius: 3px;
        padding: 0.45rem 1.35rem 1.25rem;
        box-shadow: 6px 6px 0 rgba(32, 35, 31, 0.05);
    }
    [data-baseweb="tab-list"] {
        gap: 1.5rem;
    }
    [data-baseweb="tab"] {
        color: var(--muted);
        font-weight: 700;
    }
    [aria-selected="true"] {
        color: var(--brand) !important;
        border-bottom-color: var(--brand) !important;
    }
    [data-testid="stDataFrame"] {
        border: 1px solid var(--line);
        border-radius: 10px;
        overflow: hidden;
    }
    .stDownloadButton button {
        width: 100%;
        border-radius: 9px;
        border: 1px solid #d1d5db;
        color: var(--ink);
        background: white;
        font-weight: 700;
    }
    @media (max-width: 900px) {
        .kpi-grid { grid-template-columns: repeat(2, 1fr); }
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="hero">
      <div>
        <div class="eyebrow">Annual review / 2026</div>
        <h1>The commerce journal</h1>
        <p>Sales, returns, and the people behind the numbers</p>
      </div>
    </div>
    """,
    unsafe_allow_html=True,
)


@st.cache_data
def load_csv(name: str) -> pd.DataFrame:
    return pd.read_csv(BI_DIR / name)


monthly = load_csv("monthly_revenue_returns.csv")
category = load_csv("category_profitability.csv")
rfm = load_csv("customer_rfm.csv")

total_revenue = float(monthly["revenue"].sum())
average_return_rate = float(monthly["return_rate_pct"].mean())
top_category = category.sort_values("profit", ascending=False).iloc[0]
rfm_segment_counts = rfm["rfm_segment"].value_counts()
largest_segment = rfm_segment_counts.index[0]

st.markdown(
    f"""
    <div class="kpi-grid">
      <div class="kpi-card">
        <div class="kpi-label">Total revenue</div>
        <div class="kpi-value">${total_revenue:,.0f}</div>
        <div class="kpi-sub">Completed orders</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-label">Average return rate</div>
        <div class="kpi-value">{average_return_rate:.2f}%</div>
        <div class="kpi-sub">Across all active months</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-label">Top profit category</div>
        <div class="kpi-value">{top_category["category"]}</div>
        <div class="kpi-sub">${top_category["profit"]:,.0f} profit</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-label">Largest RFM segment</div>
        <div class="kpi-value">{largest_segment}</div>
        <div class="kpi-sub">{int(rfm_segment_counts.iloc[0]):,} customers</div>
      </div>
    </div>
    """,
    unsafe_allow_html=True,
)

tab1, tab2, tab3, tab4 = st.tabs(
    ["Revenue & Returns", "Category Profitability", "RFM Segments", "Data"]
)

with tab1:
    st.subheader("Monthly Revenue & Return Rate")
    fig, ax1 = plt.subplots(figsize=(12, 4.2), dpi=150)
    ax1.plot(monthly["month"], monthly["revenue"], color="#2549d7", linewidth=2.8, marker="o")
    ax1.fill_between(
        range(len(monthly)),
        monthly["revenue"],
        color="#2549d7",
        alpha=0.10,
    )
    ax1.set_ylabel("Revenue")
    ax1.grid(axis="y", color="#e5e7eb", linewidth=0.8)
    ax1.spines[["top", "right", "left"]].set_visible(False)
    ax1.tick_params(axis="x", rotation=45)
    ax1.yaxis.set_major_formatter(lambda value, _: f"${value / 1000:.0f}k")

    ax2 = ax1.twinx()
    ax2.plot(monthly["month"], monthly["return_rate_pct"], color="#ef6a52", linewidth=2.2, marker="o")
    ax2.set_ylabel("Return rate")
    ax2.spines[["top"]].set_visible(False)
    ax2.set_ylim(bottom=0)
    fig.tight_layout()
    st.pyplot(fig, use_container_width=True)
    plt.close(fig)
    st.dataframe(monthly, use_container_width=True)

with tab2:
    st.subheader("Profit Margin by Category")
    category_sorted = category.sort_values("profit_margin_pct", ascending=True)
    fig, ax = plt.subplots(figsize=(11, 4.6), dpi=150)
    colors = sns.light_palette("#2549d7", n_colors=len(category_sorted), reverse=False)
    ax.barh(category_sorted["category"], category_sorted["profit_margin_pct"], color=colors)
    ax.set_xlabel("Profit margin (%)")
    ax.grid(axis="x", color="#e5e7eb", linewidth=0.8)
    ax.spines[["top", "right", "left"]].set_visible(False)
    for index, value in enumerate(category_sorted["profit_margin_pct"]):
        ax.text(value + 0.4, index, f"{value:.1f}%", va="center", fontsize=9)
    fig.tight_layout()
    st.pyplot(fig, use_container_width=True)
    plt.close(fig)
    st.dataframe(category, use_container_width=True)

with tab3:
    st.subheader("Customer RFM Segment Distribution")
    segment_sorted = rfm_segment_counts.sort_values(ascending=True)
    fig, ax = plt.subplots(figsize=(11, 4.6), dpi=150)
    colors = sns.light_palette("#718b72", n_colors=len(segment_sorted), reverse=False)
    ax.barh(segment_sorted.index, segment_sorted.values, color=colors)
    ax.set_xlabel("Customers")
    ax.grid(axis="x", color="#e5e7eb", linewidth=0.8)
    ax.spines[["top", "right", "left"]].set_visible(False)
    for index, value in enumerate(segment_sorted.values):
        ax.text(value + max(segment_sorted.values) * 0.01, index, f"{value:,}", va="center", fontsize=9)
    fig.tight_layout()
    st.pyplot(fig, use_container_width=True)
    plt.close(fig)
    st.dataframe(rfm, use_container_width=True)

with tab4:
    st.subheader("Database and BI-ready Data")

    if (DATA_DIR / "ecommerce.db").exists():
        connection = sqlite3.connect(DATA_DIR / "ecommerce.db")
        table_names = pd.read_sql_query(
            "SELECT name FROM sqlite_master WHERE type='table' ORDER BY name",
            connection,
        )
        connection.close()
        st.write("SQLite tables:", ", ".join(table_names["name"]))

    left, right = st.columns(2)
    for column, (name, frame) in zip(
        (left, right),
        (
            ("Monthly Revenue", monthly),
            ("Category Profitability", category),
        ),
    ):
        with column:
            st.download_button(
                f"Download {name}",
                frame.to_csv(index=False).encode("utf-8"),
                file_name=f"{name.lower().replace(' ', '_')}.csv",
                mime="text/csv",
            )

    st.download_button(
        "Download Customer RFM",
        rfm.to_csv(index=False).encode("utf-8"),
        file_name="customer_rfm.csv",
        mime="text/csv",
    )

with st.sidebar:
    st.markdown(
        """
        <div style="padding: 0.25rem 0 1.25rem;">
          <div style="font-size:1.35rem;font-weight:850;letter-spacing:-0.03em;">Commerce<span style="color:#a5b4fc;">OS</span></div>
          <div style="color:#9ca3af;font-size:0.78rem;margin-top:0.25rem;">E-commerce intelligence</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.markdown("---")
    st.markdown("**Dashboard view**")
    st.caption("Executive overview")
    st.markdown("---")
    st.markdown("**Data source**")
    st.caption("SQLite analytics warehouse")
    st.code("data/ecommerce.db", language="text")
    st.markdown("---")
    st.success("Pipeline is ready")
