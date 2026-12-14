
import sys
from pathlib import Path

import streamlit as st
import pandas as pd
import plotly.express as px


# ============================================================
# 1. PROJECT CONFIGURATION
# ============================================================

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DASHBOARD_DIR = Path(__file__).resolve().parent
STYLES_DIR = DASHBOARD_DIR / "styles"

sys.path.insert(0, str(PROJECT_ROOT))

from src.utils.db_connection import get_engine


st.set_page_config(
    page_title="MarketPulse 500 | Market Intelligence",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================================
# 2. NAVIGATION CONFIGURATION
# ============================================================

PAGE_OPTIONS = [
    "Home",
    "Market Overview",
    "Dataset Explorer",
    "Stock Analysis",
    "Investment Insights"
]

NAVIGATION_KEY = "marketpulse_navigation"


def navigate_to(destination):
    """Navigate from a Home page card."""

    if destination in PAGE_OPTIONS:
        st.session_state[NAVIGATION_KEY] = destination
        st.query_params["page"] = destination


def sync_sidebar_navigation():
    """Update the URL when the sidebar selection changes."""

    selected_page = st.session_state[NAVIGATION_KEY]

    if selected_page in PAGE_OPTIONS:
        st.query_params["page"] = selected_page


# Initialize navigation before creating the radio widget.
requested_page = st.query_params.get("page")

if requested_page in PAGE_OPTIONS:
    st.session_state[NAVIGATION_KEY] = requested_page

elif NAVIGATION_KEY not in st.session_state:
    st.session_state[NAVIGATION_KEY] = "Home"


# ============================================================
# 3. LOAD CSS
# ============================================================

def load_css():
    """Load the dashboard stylesheets."""

    css_files = [
        "global.css",
        "sidebar.css",
        "home.css",
        "dashboard.css"
    ]

    css_content = ""

    for filename in css_files:

        css_path = STYLES_DIR / filename

        if css_path.exists():
            css_content += (
                css_path.read_text(encoding="utf-8") + "\n"
            )

    if css_content:
        st.html(f"<style>{css_content}</style>")


load_css()


# ============================================================
# 4. DATABASE
# ============================================================

@st.cache_data(ttl=300)
def load_stock_data():
    """Load stock records from PostgreSQL."""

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
    st.exception(error)
    st.stop()


if df.empty:
    st.warning("No stock records were found in the database.")
    st.stop()


# ============================================================
# 5. DATA PREPARATION
# ============================================================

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
    df[column] = pd.to_numeric(
        df[column],
        errors="coerce"
    )


total_stocks = len(df)

total_industries = df["industry"].nunique()

gainers_count = int(
    (df["change_pct"] > 0).sum()
)

losers_count = int(
    (df["change_pct"] < 0).sum()
)


# ============================================================
# 6. REUSABLE PAGE HEADER
# ============================================================

def page_header(eyebrow, title, subtitle):
    """Render a consistent header across dashboard pages."""

    st.html(
        f"""
        <div class="dashboard-header">
            <div>
                <div class="eyebrow">{eyebrow}</div>
                <h1>{title}</h1>
                <div class="dashboard-subtitle">
                    {subtitle}
                </div>
            </div>
        </div>
        """
    )


# ============================================================
# 7. HOME PAGE
# ============================================================

def render_home_page():
    """Render the Home page and functional navigation cards."""

    # --------------------------------------------------------
    # HOME HEADER
    # --------------------------------------------------------

    st.html(
        """
        <div class="home-page">

            <div class="home-header">

                <div>
                    <div class="eyebrow">
                        MARKET INTELLIGENCE PLATFORM
                    </div>

                    <h1>
                        Welcome to
                        <span>MarketPulse 500</span>
                    </h1>

                    <p class="header-description">
                        Your workspace for exploring NIFTY 500
                        market data, industry trends and stock performance.
                    </p>
                </div>

                <div class="header-icon">
                    ↗
                </div>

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

        </div>
        """
    )

    # --------------------------------------------------------
    # FEATURE CARDS
    # --------------------------------------------------------

    st.markdown("### Explore your workspace")

    st.caption("05 MODULES")

    feature_cards = [
        {
            "icon": "▥",
            "title": "Market Dashboard",
            "description": (
                "Explore market performance, industry distribution "
                "and top gainers and losers."
            ),
            "destination": "Market Overview",
            "button": "Open Market Dashboard →"
        },
        {
            "icon": "▤",
            "title": "Dataset Explorer",
            "description": (
                "Search, filter and inspect the NIFTY 500 stock dataset."
            ),
            "destination": "Dataset Explorer",
            "button": "Explore Dataset →"
        },
        {
            "icon": "⌁",
            "title": "Stock Analysis",
            "description": (
                "Examine individual stock prices and trading range metrics."
            ),
            "destination": "Stock Analysis",
            "button": "Analyze Stocks →"
        },
        {
            "icon": "✧",
            "title": "Investment Insights",
            "description": (
                "Apply transparent screening rules to identify stocks "
                "matching selected criteria."
            ),
            "destination": "Investment Insights",
            "button": "Explore Insights →"
        },
        {
            "icon": "◉",
            "title": "Data Infrastructure",
            "description": (
                "Stock information is loaded from PostgreSQL "
                "through the project's analytics pipeline."
            ),
            "destination": None,
            "button": "PostgreSQL Connected"
        }
    ]

    # Display three cards per row.
    for start in range(0, len(feature_cards), 3):

        columns = st.columns(3, gap="medium")

        current_cards = feature_cards[start:start + 3]

        for column, card in zip(columns, current_cards):

            with column:

                with st.container(border=True):

                    st.markdown(
                        f"### {card['icon']} {card['title']}"
                    )

                    st.write(card["description"])

                    st.write("")

                    if card["destination"] is not None:

                        st.button(
                            card["button"],
                            key=f"home_{card['destination']}",
                            use_container_width=True,
                            on_click=navigate_to,
                            args=(card["destination"],)
                        )

                    else:

                        st.button(
                            card["button"],
                            key="home_infrastructure",
                            use_container_width=True,
                            disabled=True
                        )

    st.divider()

    st.caption(
        "MarketPulse 500 · Market Intelligence · "
        "Snapshot-based analytics platform"
    )


# ============================================================
# 8. SIDEBAR
# ============================================================

with st.sidebar:

    # Use st.html instead of st.markdown for raw HTML.
    st.html(
        """
        <div class="brand">

            <div class="brand-icon">
                ↗
            </div>

            <div class="brand-details">

                <div class="brand-name">
                    MarketPulse
                </div>

                <div class="brand-subtitle">
                    500 INTELLIGENCE
                </div>

            </div>

        </div>

        <div class="nav-heading">
            WORKSPACE
        </div>
        """
    )

    page = st.radio(
        "Navigation",
        PAGE_OPTIONS,
        key=NAVIGATION_KEY,
        label_visibility="collapsed",
        on_change=sync_sidebar_navigation
    )

    st.divider()

    st.markdown("**DATA SOURCE**")

    st.success("PostgreSQL Connected")

    st.caption(
        f"{total_stocks:,} stock records loaded"
    )

    if st.button(
        "↻ Refresh Market Data",
        use_container_width=True
    ):
        load_stock_data.clear()
        st.rerun()

    st.divider()

    st.html(
        """
        <div class="sidebar-footer">

            <div class="footer-avatar">
                MP
            </div>

            <div>
                <strong>MarketPulse 500</strong>
                <span>Market Intelligence Platform</span>
            </div>

        </div>
        """
    )


# ============================================================
# 9. HOME PAGE ROUTING
# ============================================================

if page == "Home":

    render_home_page()


# ============================================================
# 10. MARKET OVERVIEW
# ============================================================

elif page == "Market Overview":

    page_header(
        "MARKET INTELLIGENCE",
        "Market Dashboard",
        "Explore NIFTY 500 market performance, industry distribution "
        "and stock movements."
    )

    st.markdown("### Market at a Glance")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Total Stocks",
        f"{total_stocks:,}"
    )

    c2.metric(
        "Industries",
        f"{total_industries:,}"
    )

    c3.metric(
        "Market Gainers",
        f"{gainers_count:,}"
    )

    c4.metric(
        "Market Losers",
        f"{losers_count:,}"
    )

    st.divider()

    st.markdown("### Industry Distribution")

    st.caption(
        "Number of stocks represented across different industries."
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

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with stats_col:

        st.markdown("#### Industry Breakdown")

        st.dataframe(
            industry_data,
            use_container_width=True,
            hide_index=True,
            height=350
        )

    st.divider()

    st.markdown("### Market Movers")

    st.caption(
        "Stocks with the strongest positive and negative percentage changes."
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
        "Snapshot-based market analytics. These figures represent "
        "the loaded dataset, not live exchange prices."
    )


# ============================================================
# 11. DATASET EXPLORER
# ============================================================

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

    industries = sorted(
        df["industry"].dropna().unique().tolist()
    )

    selected_industries = st.multiselect(
        "Filter by industry",
        industries
    )

    filtered_df = df.copy()

    if search:

        company_match = (
            filtered_df["company_name"]
            .astype("string")
            .str.contains(search, case=False, na=False)
        )

        symbol_match = (
            filtered_df["symbol"]
            .astype("string")
            .str.contains(search, case=False, na=False)
        )

        filtered_df = filtered_df[
            company_match | symbol_match
        ]

    if selected_industries:

        filtered_df = filtered_df[
            filtered_df["industry"].isin(selected_industries)
        ]

    st.metric(
        "Matching Stocks",
        f"{len(filtered_df):,}"
    )

    st.dataframe(
        filtered_df,
        use_container_width=True,
        hide_index=True
    )

    st.download_button(
        label="Download Filtered Dataset",
        data=filtered_df.to_csv(index=False).encode("utf-8"),
        file_name="marketpulse_filtered_stocks.csv",
        mime="text/csv"
    )


# ============================================================
# 12. STOCK ANALYSIS
# ============================================================

elif page == "Stock Analysis":

    page_header(
        "INDIVIDUAL STOCK INSIGHTS",
        "Stock Analysis",
        "Examine individual stock prices and trading range metrics."
    )

    available_symbols = sorted(
        df["symbol"].dropna().unique().tolist()
    )

    if not available_symbols:

        st.warning("No stock symbols are available.")
        st.stop()

    selected_symbol = st.selectbox(
        "Select a stock",
        available_symbols
    )

    matching_stock = df[
        df["symbol"] == selected_symbol
    ]

    if matching_stock.empty:

        st.warning("No data found for the selected stock.")
        st.stop()

    stock = matching_stock.iloc[0]

    st.subheader(stock["company_name"])

    st.caption(
        f'{stock["symbol"]} · {stock["industry"]}'
    )

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Last Traded Price",
        (
            f'₹{stock["last_traded_price"]:,.2f}'
            if pd.notna(stock["last_traded_price"])
            else "N/A"
        )
    )

    c2.metric(
        "Previous Close",
        (
            f'₹{stock["previous_close"]:,.2f}'
            if pd.notna(stock["previous_close"])
            else "N/A"
        )
    )

    c3.metric(
        "Change %",
        (
            f'{stock["change_pct"]:.2f}%'
            if pd.notna(stock["change_pct"])
            else "N/A"
        )
    )

    c4.metric(
        "Daily Range",
        (
            f'₹{stock["daily_range"]:,.2f}'
            if pd.notna(stock["daily_range"])
            else "N/A"
        )
    )

    st.divider()

    st.markdown("### Price Snapshot")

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

    if price_data.empty:

        st.warning("Price information is unavailable.")

    else:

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

        st.plotly_chart(
            fig,
            use_container_width=True
        )


# ============================================================
# 13. INVESTMENT INSIGHTS
# ============================================================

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

    st.metric(
        "Stocks Matching Criteria",
        f"{len(screened):,}"
    )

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
