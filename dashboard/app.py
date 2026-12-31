import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Bluestock | Mutual Fund Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --------------------------------------------------
# THEME AND STYLING
# --------------------------------------------------

st.markdown("""
<style>
    .main {
        background-color: #f7f9fc;
    }

    .block-container {
        padding-top: 1.5rem;
        padding-bottom: 2rem;
    }

    h1, h2, h3 {
        color: #17365D !important;
    }

    [data-testid="stMetric"] {
        background-color: #ffffff !important;
        border: 1px solid #dce3ed;
        padding: 18px;
        border-radius: 10px;
    }

    [data-testid="stMetric"] label,
    [data-testid="stMetric"] label p,
    [data-testid="stMetricValue"],
    [data-testid="stMetricDelta"] {
        color: #17365D !important;
    }
</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# DATA PATHS
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "processed"

FILES = {
    "transactions": "1788499980509-304c1255-08_investor_transactions.csv",
    "holdings": "1788499982117-e3d6ab98-09_portfolio_holdings.csv",
    "benchmark": "1788499982615-f9647ab2-10_benchmark_indices.csv",
    "fund_master": "1788499983024-b042c300-01_fund_master.csv",
    "nav": "1788499983331-4389156d-02_nav_history.csv",
    "aum": "1788499984134-b0cbf625-03_aum_by_fund_house.csv",
    "sip": "monthly_sip_inflows_fixed.csv",
    "category": "category_inflows_fixed.csv",
    "folios": "industry_folio_count_fixed.csv",
    "performance": "1788499985420-bb134abf-07_scheme_performance.csv"
}

# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------

@st.cache_data
def load_data():
    data = {}

    for key, filename in FILES.items():
        file_path = DATA_DIR / filename

        if not file_path.exists():
            raise FileNotFoundError(f"Dataset not found: {file_path}")

        data[key] = pd.read_csv(file_path)

    return data


try:
    data = load_data()
except Exception as error:
    st.error(f"Unable to load datasets: {error}")
    st.stop()

# --------------------------------------------------
# SIDEBAR NAVIGATION
# --------------------------------------------------

st.sidebar.title("📊 Bluestock Analytics")
st.sidebar.caption("Mutual Fund Intelligence Platform")

page = st.sidebar.radio(
    "Navigate Dashboard",
    [
        "Industry Overview",
        "Fund Performance",
        "Investor Analytics",
        "SIP & Market Trends"
    ]
)

st.sidebar.divider()
st.sidebar.info("Data period: January 2022 – December 2025")

# --------------------------------------------------
# COMMON HELPERS
# --------------------------------------------------

def format_crore(value):
    return f"₹{value:,.0f} Cr"

def format_lakh_crore(value):
    return f"₹{value:,.2f} L Cr"

def section_title(title, description=None):
    st.subheader(title)
    if description:
        st.caption(description)

# --------------------------------------------------
# DASHBOARD HEADER
# --------------------------------------------------

st.title("Bluestock Mutual Fund Analytics")
st.caption(
    "Industry trends | Fund performance | Investor behaviour | SIP analytics"
)
st.divider()

# --------------------------------------------------
# PAGE 1: INDUSTRY OVERVIEW
# --------------------------------------------------

if page == "Industry Overview":

    section_title(
        "Industry Overview",
        "Indian mutual fund industry trends and key indicators"
    )

    aum = data["aum"].copy()
    sip = data["sip"].copy()
    folios = data["folios"].copy()

    aum["date"] = pd.to_datetime(aum["date"])
    sip["month"] = pd.to_datetime(sip["month"])
    folios["month"] = pd.to_datetime(folios["month"])

    latest_aum_date = aum["date"].max()
    latest_aum = aum[aum["date"] == latest_aum_date]

    total_aum = latest_aum["aum_crore"].sum()
    latest_sip = sip.sort_values("month").iloc[-1]
    latest_folios = folios.sort_values("month").iloc[-1]

    # KPI CARDS
    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total AUM",
        format_lakh_crore(total_aum / 100000)
    )

    col2.metric(
        "Monthly SIP Inflows",
        format_crore(latest_sip["sip_inflow_crore"])
    )

    col3.metric(
        "Total Folios",
        f'{latest_folios["total_folios_crore"]:.2f} Cr'
    )

    col4.metric(
        "Tracked Schemes",
        f'{data["fund_master"]["amfi_code"].nunique():,}'
    )

    st.caption(
        f"AUM as of {latest_aum_date:%d %b %Y} | "
        f"SIP and folio figures as of December 2025. "
        "Scheme count represents the project's dataset."
    )

    st.divider()

    # AUM TREND
    section_title("AUM Growth by Fund House")

    aum_trend = (
        aum.groupby("date", as_index=False)["aum_crore"]
        .sum()
    )

    fig_aum = px.line(
        aum_trend,
        x="date",
        y="aum_crore",
        markers=True,
        title="Total Mutual Fund AUM Trend (2022–2025)",
        labels={
            "date": "Date",
            "aum_crore": "AUM (₹ Crore)"
        }
    )

    fig_aum.update_layout(
        template="plotly_dark",
        hovermode="x unified"
    )

    st.plotly_chart(fig_aum, use_container_width=True)

    # AUM BY AMC
    section_title("AUM by Asset Management Company")

    amc_aum = latest_aum.sort_values(
        "aum_crore",
        ascending=True
    )

    fig_amc = px.bar(
        amc_aum,
        x="aum_crore",
        y="fund_house",
        orientation="h",
        text="aum_crore",
        title="Latest AUM by Fund House",
        labels={
            "aum_crore": "AUM (₹ Crore)",
            "fund_house": "Fund House"
        }
    )

    fig_amc.update_layout(
        template="plotly_dark",
        yaxis_title="",
        xaxis_title="AUM (₹ Crore)"
    )

    st.plotly_chart(fig_amc, use_container_width=True)
    # --------------------------------------------------
# PAGE 2: FUND PERFORMANCE
# --------------------------------------------------

elif page == "Fund Performance":

    section_title(
        "Fund Performance",
        "Compare mutual fund returns, risk and overall rankings"
    )

    scorecard = pd.read_csv(BASE_DIR / "fund_scorecard.csv")
    performance = data["performance"].copy()
    master = data["fund_master"].copy()

    # Merge fund house and plan information
    scorecard = scorecard.merge(
        master[["amfi_code", "fund_house", "plan"]],
        on="amfi_code",
        how="left"
    )

    # SIDEBAR FILTERS
    st.sidebar.subheader("Performance Filters")

    fund_houses = ["All"] + sorted(
        scorecard["fund_house"].dropna().unique().tolist()
    )

    categories = ["All"] + sorted(
        scorecard["category"].dropna().unique().tolist()
    )

    plans = ["All"] + sorted(
        scorecard["plan"].dropna().unique().tolist()
    )

    selected_house = st.sidebar.selectbox(
        "Fund House", fund_houses
    )

    selected_category = st.sidebar.selectbox(
        "Category", categories
    )

    selected_plan = st.sidebar.selectbox(
        "Plan", plans
    )

    filtered = scorecard.copy()

    if selected_house != "All":
        filtered = filtered[
            filtered["fund_house"] == selected_house
        ]

    if selected_category != "All":
        filtered = filtered[
            filtered["category"] == selected_category
        ]

    if selected_plan != "All":
        filtered = filtered[
            filtered["plan"] == selected_plan
        ]

    # KPI CARDS
    c1, c2, c3 = st.columns(3)

    c1.metric("Funds Available", len(filtered))

    if not filtered.empty:
        top_fund = filtered.sort_values(
            "fund_score", ascending=False
        ).iloc[0]

        c2.metric(
            "Top Fund",
            top_fund["scheme_name"].split(" Fund")[0]
        )

        c3.metric(
            "Average 3-Year CAGR",
            f'{filtered["cagr_3yr_pct"].mean():.2f}%'
        )

    st.divider()

    # RISK VS RETURN SCATTER
    section_title("Return vs Risk Analysis")

    fig_risk = px.scatter(
        filtered,
        x="max_drawdown_pct",
        y="cagr_3yr_pct",
        size="fund_score",
        color="category",
        hover_name="scheme_name",
        hover_data=[
            "sharpe_ratio_calculated",
            "expense_ratio_pct",
            "fund_score"
        ],
        title="3-Year CAGR vs Maximum Drawdown",
        labels={
            "max_drawdown_pct": "Maximum Drawdown (%)",
            "cagr_3yr_pct": "3-Year CAGR (%)"
        }
    )

    fig_risk.update_layout(template="plotly_dark")
    st.plotly_chart(fig_risk, use_container_width=True)

    # FUND SCORECARD
    section_title("Fund Performance Scorecard")

    display_columns = [
        "overall_rank",
        "scheme_name",
        "category",
        "cagr_3yr_pct",
        "sharpe_ratio_calculated",
        "alpha_annual_pct",
        "expense_ratio_pct",
        "max_drawdown_pct",
        "fund_score"
    ]

    st.dataframe(
        filtered[display_columns].sort_values("overall_rank"),
        use_container_width=True,
        hide_index=True
    )

    # NAV VS BENCHMARK
    section_title("NAV vs Benchmark Comparison")

    fund_options = filtered["scheme_name"].tolist()

    if fund_options:
        selected_fund = st.selectbox(
            "Select Fund for NAV Comparison",
            fund_options
        )

        selected_code = filtered.loc[
            filtered["scheme_name"] == selected_fund,
            "amfi_code"
        ].iloc[0]

        nav_data = data["nav"].copy()
        benchmark_data = data["benchmark"].copy()

        nav_data["date"] = pd.to_datetime(nav_data["date"])
        benchmark_data["date"] = pd.to_datetime(
            benchmark_data["date"]
        )

        nav_selected = nav_data[
            nav_data["amfi_code"] == selected_code
        ].sort_values("date")

        if not nav_selected.empty:
            fig_nav = go.Figure()

            fig_nav.add_trace(
                go.Scatter(
                    x=nav_selected["date"],
                    y=nav_selected["nav"] /
                    nav_selected["nav"].iloc[0] * 100,
                    name="Fund NAV",
                    mode="lines"
                )
            )

            index_options = benchmark_data[
                "index_name"
            ].unique().tolist()

            selected_index = st.selectbox(
                "Select Benchmark",
                index_options
            )

            benchmark_selected = benchmark_data[
                benchmark_data["index_name"] == selected_index
            ].sort_values("date")

            if not benchmark_selected.empty:
                fig_nav.add_trace(
                    go.Scatter(
                        x=benchmark_selected["date"],
                        y=benchmark_selected["close_value"] /
                        benchmark_selected["close_value"].iloc[0] * 100,
                        name=selected_index,
                        mode="lines"
                    )
                )

            fig_nav.update_layout(
                title="Indexed Growth Comparison (Base = 100)",
                xaxis_title="Date",
                yaxis_title="Indexed Value",
                template="plotly_dark"
            )

            st.plotly_chart(
                fig_nav,
                use_container_width=True
            )

    else:
        st.warning("No funds match the selected filters.")

        # --------------------------------------------------
# PAGE 3: INVESTOR ANALYTICS
# --------------------------------------------------

elif page == "Investor Analytics":

    section_title(
        "Investor Analytics",
        "Investor demographics, transaction patterns and behaviour"
    )

    transactions = data["transactions"].copy()

    transactions["transaction_date"] = pd.to_datetime(
        transactions["transaction_date"]
    )

    # SIDEBAR FILTERS
    st.sidebar.subheader("Investor Filters")

    states = ["All"] + sorted(
        transactions["state"].dropna().unique().tolist()
    )

    age_groups = ["All"] + sorted(
        transactions["age_group"].dropna().unique().tolist()
    )

    city_tiers = ["All"] + sorted(
        transactions["city_tier"].dropna().unique().tolist()
    )

    selected_state = st.sidebar.selectbox(
        "State", states
    )

    selected_age = st.sidebar.selectbox(
        "Age Group", age_groups
    )

    selected_city_tier = st.sidebar.selectbox(
        "City Tier", city_tiers
    )

    filtered_txn = transactions.copy()

    if selected_state != "All":
        filtered_txn = filtered_txn[
            filtered_txn["state"] == selected_state
        ]

    if selected_age != "All":
        filtered_txn = filtered_txn[
            filtered_txn["age_group"] == selected_age
        ]

    if selected_city_tier != "All":
        filtered_txn = filtered_txn[
            filtered_txn["city_tier"] == selected_city_tier
        ]

    # KPI CARDS
    col1, col2, col3 = st.columns(3)

    total_amount = filtered_txn["amount_inr"].sum()
    investor_count = filtered_txn["investor_id"].nunique()
    transaction_count = len(filtered_txn)

    col1.metric(
        "Total Transaction Value",
        f"₹{total_amount / 10000000:.2f} Cr"
    )

    col2.metric(
        "Unique Investors",
        f"{investor_count:,}"
    )

    col3.metric(
        "Total Transactions",
        f"{transaction_count:,}"
    )

    st.divider()

    # TRANSACTION AMOUNT BY STATE
    section_title("Transaction Amount by State")

    state_data = (
        filtered_txn.groupby("state", as_index=False)
        ["amount_inr"].sum()
        .sort_values("amount_inr", ascending=False)
    )

    fig_state = px.bar(
        state_data,
        x="state",
        y="amount_inr",
        title="Total Investment Amount by State",
        labels={
            "state": "State",
            "amount_inr": "Transaction Amount (₹)"
        },
        text_auto=".3s"
    )

    fig_state.update_layout(
        template="plotly_dark",
        xaxis_tickangle=-45
    )

    st.plotly_chart(
        fig_state,
        use_container_width=True
    )

    # TRANSACTION TYPE DISTRIBUTION
    section_title("Transaction Type Distribution")

    transaction_types = (
        filtered_txn.groupby("transaction_type", as_index=False)
        ["amount_inr"].sum()
    )

    fig_type = px.pie(
        transaction_types,
        names="transaction_type",
        values="amount_inr",
        hole=0.45,
        title="Transaction Value by Type"
    )

    fig_type.update_layout(template="plotly_dark")

    st.plotly_chart(
        fig_type,
        use_container_width=True
    )

    # AGE GROUP VS AVERAGE SIP AMOUNT
    section_title("Age Group vs Average SIP Amount")

    sip_data = filtered_txn[
        filtered_txn["transaction_type"].str.upper() == "SIP"
    ]

    age_sip = (
        sip_data.groupby("age_group", as_index=False)
        ["amount_inr"].mean()
    )

    fig_age = px.bar(
        age_sip,
        x="age_group",
        y="amount_inr",
        title="Average SIP Transaction Amount by Age Group",
        labels={
            "age_group": "Age Group",
            "amount_inr": "Average SIP Amount (₹)"
        },
        text_auto=".2s"
    )

    fig_age.update_layout(template="plotly_dark")

    st.plotly_chart(
        fig_age,
        use_container_width=True
    )

    # MONTHLY TRANSACTION VOLUME
    section_title("Monthly Transaction Volume")

    monthly_txn = (
        filtered_txn
        .groupby(
            filtered_txn["transaction_date"].dt.to_period("M")
        )
        .size()
        .reset_index(name="transaction_count")
    )

    monthly_txn["month"] = (
        monthly_txn["transaction_date"].astype(str)
    )

    fig_monthly = px.line(
        monthly_txn,
        x="month",
        y="transaction_count",
        markers=True,
        title="Monthly Number of Transactions",
        labels={
            "month": "Month",
            "transaction_count": "Number of Transactions"
        }
    )

    fig_monthly.update_layout(
        template="plotly_dark",
        xaxis_tickangle=-45
    )

    st.plotly_chart(
        fig_monthly,
        use_container_width=True
    )

    # ============================================================
# PAGE 4: SIP & MARKET TRENDS
# ============================================================

elif page == "SIP & Market Trends":

    st.title("SIP & Market Trends")
    st.caption("Indian mutual fund SIP activity and market trends")

    # LOAD DATASETS
    sip_df = data["sip"].copy()
    category_df = data["category"].copy()
    benchmark_df = data["benchmark"].copy()

    sip_df["month"] = pd.to_datetime(sip_df["month"])
    category_df["month"] = pd.to_datetime(category_df["month"])
    benchmark_df["date"] = pd.to_datetime(benchmark_df["date"])

    # KPI CARDS
    section_title("SIP Industry Highlights")

    latest_sip = sip_df.sort_values("month").iloc[-1]

    k1, k2, k3 = st.columns(3)

    k1.metric(
        "Latest Monthly SIP Inflow",
        f"₹{latest_sip['sip_inflow_crore']:,.0f} Cr"
    )

    k2.metric(
        "Active SIP Accounts",
        f"{latest_sip['active_sip_accounts_crore']:.2f} Cr"
    )

    k3.metric(
        "SIP AUM",
        f"₹{latest_sip['sip_aum_lakh_crore']:.2f} L Cr"
    )

    # SIP INFLOW VS NIFTY 50
    section_title("SIP Inflows vs Nifty 50")

    nifty = benchmark_df[
        benchmark_df["index_name"].str.upper() == "NIFTY50"
    ].copy()

    nifty_monthly = (
        nifty.set_index("date")["close_value"]
        .resample("MS").last()
        .reset_index()
    )

    sip_market = pd.merge(
        sip_df[["month", "sip_inflow_crore"]],
        nifty_monthly,
        left_on="month",
        right_on="date",
        how="inner"
    )

    fig_market = go.Figure()

    fig_market.add_trace(
        go.Scatter(
            x=sip_market["month"],
            y=sip_market["sip_inflow_crore"],
            name="Monthly SIP Inflow (₹ Cr)",
            mode="lines+markers",
            yaxis="y1"
        )
    )

    fig_market.add_trace(
        go.Scatter(
            x=sip_market["month"],
            y=sip_market["close_value"],
            name="Nifty 50 Closing Value",
            mode="lines",
            yaxis="y2"
        )
    )

    fig_market.update_layout(
        title="Monthly SIP Inflows and Nifty 50 Movement (2022–2025)",
        template="plotly_dark",
        xaxis_title="Month",
        yaxis=dict(
            title="SIP Inflow (₹ Crore)",
            side="left"
        ),
        yaxis2=dict(
            title="Nifty 50 Index Value",
            overlaying="y",
            side="right"
        ),
        legend=dict(orientation="h", y=1.12)
    )

    st.plotly_chart(
        fig_market,
        use_container_width=True
    )

    # CATEGORY INFLOW HEATMAP
    section_title("Category Inflow Heatmap")

    category_pivot = category_df.pivot_table(
        index="category",
        columns="month",
        values="net_inflow_crore",
        aggfunc="sum"
    )

    category_pivot.columns = category_pivot.columns.strftime("%b %Y")

    fig_heatmap = px.imshow(
        category_pivot,
        labels={
            "x": "Month",
            "y": "Fund Category",
            "color": "Net Inflow (₹ Cr)"
        },
        aspect="auto",
        color_continuous_scale="Blues",
        title="Monthly Net Inflows by Mutual Fund Category"
    )

    fig_heatmap.update_layout(
        template="plotly_dark",
        xaxis_tickangle=-45
    )

    st.plotly_chart(
        fig_heatmap,
        use_container_width=True
    )

    # TOP 5 CATEGORIES BY FY2025 NET INFLOW
    section_title("Top 5 Categories by Net Inflow (FY2025)")

    category_totals = (
        category_df.groupby("category", as_index=False)
        ["net_inflow_crore"].sum()
        .sort_values("net_inflow_crore", ascending=False)
        .head(5)
    )

    fig_top5 = px.bar(
        category_totals,
        x="category",
        y="net_inflow_crore",
        text_auto=".2s",
        title="Top 5 Mutual Fund Categories by Net Inflow",
        labels={
            "category": "Fund Category",
            "net_inflow_crore": "Net Inflow (₹ Crore)"
        }
    )

    fig_top5.update_layout(
        template="plotly_dark",
        xaxis_tickangle=-30
    )

    st.plotly_chart(
        fig_top5,
        use_container_width=True
    )