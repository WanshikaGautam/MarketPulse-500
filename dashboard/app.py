
import sys
from pathlib import Path

import streamlit as st
import pandas as pd
import plotly.express as px

# ==================================================
# PROJECT CONFIGURATION
# ==================================================

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DASHBOARD_DIR = Path(__file__).resolve().parent

sys.path.insert(0, str(PROJECT_ROOT))

from src.utils.db_connection import get_engine


st.set_page_config(
    page_title="MarketPulse 500 | Market Intelligence",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==================================================
# EXTERNAL CSS
# ==================================================

def load_css():

    styles_dir = DASHBOARD_DIR / "styles"

    css_files = [
        "global.css",
        "sidebar.css",
        "home.css",
        "dashboard.css"
    ]

    css_content = ""

    for filename in css_files:

        path = styles_dir / filename

        if path.exists():
            css_content += path.read_text(encoding="utf-8") + "\n"

    st.markdown(
        f"<style>{css_content}</style>",
        unsafe_allow_html=True
    )


load_css()


# ==================================================
# HTML COMPONENTS
# ==================================================

def render_html(filename):

    path = DASHBOARD_DIR / "components" / filename

    if not path.exists():
        return False

    html = path.read_text(encoding="utf-8").strip()

    if not html:
        return False

    st.markdown(html, unsafe_allow_html=True)

    return True


# ==================================================
# DATABASE
# ==================================================

@st.cache_data(ttl=300)
def load_stock_data():

    engine = get_engine()

    query = """
        SELECT
            stock_id,
            company_name,
            symbol,
            industry,
            series,
            open,
            high,
            low,
            previous_close,
            last_traded_price,
            change,
            daily_range,
            change_pct,
            intraday_range_pct
        FROM stocks
        ORDER BY company_name;
    """

    try:
        with engine.connect() as connection:
            data = pd.read_sql(query, connection)
    finally:
        engine.dispose()

    return data


try:
    df = load_stock_data()

except Exception as error:
    st.error("Unable to connect to PostgreSQL.")
    st.code(str(error))
    st.stop()


if df.empty:
    st.warning("No stock records found.")
    st.stop()


# ==================================================
# DATA PREPARATION
# ==================================================

numeric_columns = [
    "open",
    "high",
    "low",
    "previous_close",
    "last_traded_price",
    "change",
    "daily_range",
    "change_pct",
    "intraday_range_pct"
]

for column in numeric_columns:
    df[column] = pd.to_numeric(df[column], errors="coerce")


total_stocks = len(df)
total_industries = df["industry"].nunique()

gainers_count = int((df["change_pct"] > 0).sum())
losers_count = int((df["change_pct"] < 0).sum())


# ==================================================
# SIDEBAR
# ==================================================

with st.sidebar:

    st.markdown(
        """
        <div class="brand">
            <div class="brand-icon">↗</div>
            <div class="brand-details">
                <div class="brand-name">MarketPulse</div>
                <div class="brand-subtitle">500 INTELLIGENCE</div>
            </div>
        </div>
        <div class="nav-heading">WORKSPACE</div>
        """,
        unsafe_allow_html=True
    )

    page = st.radio(
        "Navigation",
        [
            "Home",
            "Market Overview",
            "Dataset Explorer",
            "Stock Analysis",
            "Investment Insights"
        ],
        label_visibility="collapsed",
        key="marketpulse_navigation"
    )

    st.divider()

    st.markdown("**DATA SOURCE**")
    st.success("PostgreSQL Connected")

    st.caption(f"{total_stocks:,} stock records loaded")

    if st.button("↻ Refresh Market Data", use_container_width=True):
        st.cache_data.clear()
        st.rerun()

    st.divider()

    st.markdown(
        """
        <div class="sidebar-footer">
            <div class="footer-avatar">MP</div>
            <div>
                <strong>MarketPulse 500</strong>
                <span>Market Intelligence Platform</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )


# ==================================================
# REUSABLE HEADER
# ==================================================

def page_header(eyebrow, title, subtitle):

    st.markdown(
        f"""
        <div class="dashboard-header">
            <div>
                <div class="eyebrow">{eyebrow}</div>
                <h1>{title}</h1>
                <div class="dashboard-subtitle">{subtitle}</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )


# ==================================================
# HOME
# ==================================================

if page == "Home":

    if not render_html("home.html"):

        st.markdown(
            """
            <div class="home-page">

                <div class="home-header">
                    <div>
                        <div class="eyebrow">
                            MARKET INTELLIGENCE PLATFORM
                        </div>
                        <h1>Welcome to <span>MarketPulse 500</span></h1>
                        <p class="header-description">
                            Your workspace for exploring NIFTY 500
                            market data, industry trends and stock performance.
                        </p>
                    </div>
                    <div class="header-icon">↗</div>
                </div>

                <div class="welcome-hero">
                    <div class="hero-content">
                        <div class="hero-tag">
                            ✦ DATA-DRIVEN MARKET EXPLORATION
                        </div>

                        <h2>
                            Understand the market.
                            <span>Look beyond the numbers.</span>
                        </h2>

                        <p>
                            Explore stock performance, discover industry
                            patterns and analyze market movements through
                            an interactive analytics platform.
                        </p>
                    </div>

                    <div class="hero-illustration">
                        <div class="illustration-circle">
                            <span style="font-size:75px;">📈</span>
                        </div>
                        <div class="floating-label">
                            ✦ Market Analytics
                        </div>
                    </div>
                </div>

                <div class="features-section">
                    <div class="section-heading">
                        <h2>Explore your workspace</h2>
                        <span class="feature-count">05 MODULES</span>
                    </div>

                    <div class="feature-grid">

                        <div class="feature-card">
                            <div class="feature-icon">▥</div>
                            <h3>Market Dashboard</h3>
                            <p>
                                Explore market performance, industry
                                distribution and top gainers and losers.
                            </p>
                            <div class="feature-link">Market Overview →</div>
                        </div>

                        <div class="feature-card">
                            <div class="feature-icon">▤</div>
                            <h3>Dataset Explorer</h3>
                            <p>
                                Search, filter and inspect the NIFTY 500
                                stock dataset.
                            </p>
                            <div class="feature-link">Explore Dataset →</div>
                        </div>

                        <div class="feature-card">
                            <div class="feature-icon">⌁</div>
                            <h3>Stock Analysis</h3>
                            <p>
                                Examine individual stock prices and
                                trading range metrics.
                            </p>
                            <div class="feature-link">Analyze Stocks →</div>
                        </div>

                        <div class="feature-card">
                            <div class="feature-icon">✧</div>
                            <h3>Investment Insights</h3>
                            <p>
                                Apply transparent screening rules to
                                identify stocks matching selected criteria.
                            </p>
                            <div class="feature-link">Explore Insights →</div>
                        </div>

                        <div class="feature-card">
                            <div class="feature-icon">◉</div>
                            <h3>Data Infrastructure</h3>
                            <p>
                                Data is loaded from PostgreSQL through
                                the project's analytics pipeline.
                            </p>
                            <div class="feature-link">PostgreSQL Connected</div>
                        </div>

                    </div>
                </div>

                <div class="home-footer">
                    <div>MarketPulse 500 · Market Intelligence</div>
                    <div>Snapshot-based analytics platform</div>
                </div>

            </div>
            """,
            unsafe_allow_html=True
        )


# ==================================================
# MARKET OVERVIEW
# ==================================================

elif page == "Market Overview":

    page_header(
        "MARKET INTELLIGENCE",
        "Market Dashboard",
        "Explore NIFTY 500 market performance, industry distribution "
        "and stock movements."
    )

    st.markdown("### Market at a Glance")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Total Stocks", f"{total_stocks:,}")
    c2.metric("Industries", f"{total_industries:,}")
    c3.metric("Market Gainers", f"{gainers_count:,}")
    c4.metric("Market Losers", f"{losers_count:,}")

    st.divider()

    st.markdown(
        '<div class="section-heading">Industry Distribution</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-caption">Number of stocks represented '
        'across different industries.</div>',
        unsafe_allow_html=True
    )

    industry_data = (
        df.groupby("industry")
        .size()
        .reset_index(name="stock_count")
        .sort_values("stock_count", ascending=False)
    )

    chart_col, stats_col = st.columns([1.3, 1])

    with chart_col:

        fig = px.pie(
            industry_data,
            names="industry",
            values="stock_count",
            hole=0.58,
            color_discrete_sequence=px.colors.sequential.Greens
        )

        fig.update_layout(
            height=370,
            margin=dict(t=20, b=20, l=10, r=10),
            legend_title_text="Industry",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)"
        )

        st.plotly_chart(fig, use_container_width=True)

    with stats_col:

        st.markdown("#### Industry Breakdown")

        st.dataframe(
            industry_data,
            use_container_width=True,
            hide_index=True,
            height=350
        )

    st.divider()

    st.markdown(
        '<div class="section-heading">Market Movers</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-caption">Stocks with the strongest '
        'positive and negative percentage changes.</div>',
        unsafe_allow_html=True
    )

    gainers = (
        df[df["change_pct"] > 0]
        .sort_values("change_pct", ascending=False)
        .head(5)
    )

    losers = (
        df[df["change_pct"] < 0]
        .sort_values("change_pct", ascending=True)
        .head(5)
    )

    gain_col, loss_col = st.columns(2)

    display_columns = [
        "company_name",
        "symbol",
        "last_traded_price",
        "change_pct"
    ]

    with gain_col:
        st.markdown("#### 🟢 Top 5 Gainers")
        st.dataframe(
            gainers[display_columns],
            use_container_width=True,
            hide_index=True
        )

    with loss_col:
        st.markdown("#### 🔴 Top 5 Losers")
        st.dataframe(
            losers[display_columns],
            use_container_width=True,
            hide_index=True
        )

    st.caption(
        "Snapshot-based market analytics. Figures represent the loaded "
        "dataset, not live exchange prices."
    )


# ==================================================
# DATASET EXPLORER
# ==================================================

elif page == "Dataset Explorer":

    page_header(
        "DATA EXPLORATION",
        "Dataset Explorer",
        "Search, filter and explore the NIFTY 500 stock dataset."
    )

    search = st.text_input(
        "Search company or stock symbol",
        placeholder="Example: RELIANCE"
    )

    industries = sorted(df["industry"].dropna().unique().tolist())

    selected_industries = st.multiselect(
        "Filter by industry",
        industries
    )

    filtered_df = df.copy()

    if search:
        filtered_df = filtered_df[
            filtered_df["company_name"].str.contains(
                search, case=False, na=False
            )
            |
            filtered_df["symbol"].str.contains(
                search, case=False, na=False
            )
        ]

    if selected_industries:
        filtered_df = filtered_df[
            filtered_df["industry"].isin(selected_industries)
        ]

    st.metric("Matching Stocks", len(filtered_df))

    st.dataframe(
        filtered_df,
        use_container_width=True,
        hide_index=True
    )

    st.download_button(
        "Download Filtered Dataset",
        data=filtered_df.to_csv(index=False).encode("utf-8"),
        file_name="marketpulse_filtered_stocks.csv",
        mime="text/csv"
    )


# ==================================================
# STOCK ANALYSIS
# ==================================================

elif page == "Stock Analysis":

    page_header(
        "INDIVIDUAL STOCK INSIGHTS",
        "Stock Analysis",
        "Examine individual stock prices and trading range metrics."
    )

    selected_symbol = st.selectbox(
        "Select a stock",
        sorted(df["symbol"].dropna().unique())
    )

    stock = df[df["symbol"] == selected_symbol].iloc[0]

    st.subheader(stock["company_name"])
    st.caption(f'{stock["symbol"]} · {stock["industry"]}')

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Last Traded Price",
        f'₹{stock["last_traded_price"]:,.2f}'
        if pd.notna(stock["last_traded_price"]) else "N/A"
    )

    c2.metric(
        "Previous Close",
        f'₹{stock["previous_close"]:,.2f}'
        if pd.notna(stock["previous_close"]) else "N/A"
    )

    c3.metric(
        "Change %",
        f'{stock["change_pct"]:.2f}%'
        if pd.notna(stock["change_pct"]) else "N/A"
    )

    c4.metric(
        "Daily Range",
        f'₹{stock["daily_range"]:,.2f}'
        if pd.notna(stock["daily_range"]) else "N/A"
    )

    st.divider()

    st.markdown("#### Price Snapshot")

    price_data = pd.DataFrame({
        "Price Type": [
            "Open",
            "Previous Close",
            "Low",
            "High",
            "Last Traded Price"
        ],
        "Price": [
            stock["open"],
            stock["previous_close"],
            stock["low"],
            stock["high"],
            stock["last_traded_price"]
        ]
    }).dropna()

    fig = px.bar(
        price_data,
        x="Price Type",
        y="Price",
        color="Price Type",
        color_discrete_sequence=px.colors.sequential.Greens
    )

    fig.update_layout(
        showlegend=False,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)"
    )

    st.plotly_chart(fig, use_container_width=True)


# ==================================================
# INVESTMENT INSIGHTS
# ==================================================

elif page == "Investment Insights":

    page_header(
        "RULE-BASED SCREENING",
        "Investment Insights",
        "Explore transparent stock screening indicators."
    )

    st.info(
        "These are analytical screening indicators based on a "
        "single market snapshot, not personalized investment "
        "recommendations or future price predictions."
    )

    min_change = st.slider(
        "Minimum percentage change",
        min_value=-20.0,
        max_value=20.0,
        value=0.0,
        step=0.5
    )

    screened = df[
        (df["change_pct"] >= min_change)
        & df["change_pct"].notna()
    ].copy()

    screened = screened.sort_values(
        "change_pct",
        ascending=False
    )

    st.metric("Stocks Matching Criteria", len(screened))

    st.dataframe(
        screened[
            [
                "company_name",
                "symbol",
                "industry",
                "last_traded_price",
                "change_pct",
                "intraday_range_pct"
            ]
        ],
        use_container_width=True,
        hide_index=True
    )

    st.caption(
        "A positive snapshot change does not establish future "
        "performance. Historical data and validation are needed "
        "for predictive machine learning."
    )
