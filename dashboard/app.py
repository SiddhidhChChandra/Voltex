import sys
from pathlib import Path

# Locate the root directory of the VOLTEX project.
ROOT_DIR = Path(__file__).resolve().parent.parent

# Add the project root to Python's module search path.
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))


# Import application libraries.
import streamlit as st
import yfinance as yf
import pandas as pd
import plotly.graph_objects as go

from plotly.subplots import make_subplots
from src.historical_analysis import analyze_year


# ============================================================
# 1. PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="VOLTEX | Market Intelligence",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================================
# 2. CUSTOM CSS
# ============================================================

st.markdown("""
<style>

.stApp {
    background-color: #0B1110;
    color: #E5EDE9;
}

[data-testid="stSidebar"] {
    background-color: #101A17;
    border-right: 1px solid #244638;
}

h1, h2, h3 {
    color: #E5EDE9;
}

div[data-testid="stMetric"] {
    background-color: #14221D;
    border: 1px solid #244638;
    padding: 18px;
    border-radius: 12px;
}

</style>
""", unsafe_allow_html=True)


# ============================================================
# 3. STOCK DATABASE
# ============================================================

STOCKS = {
    "Indian Market": {
        "RELIANCE": "RELIANCE.NS",
        "TCS": "TCS.NS",
        "INFOSYS": "INFY.NS",
        "HDFC BANK": "HDFCBANK.NS",
        "ICICI BANK": "ICICIBANK.NS",
        "NIFTY 50": "^NSEI"
    },

    "US Market": {
        "APPLE": "AAPL",
        "MICROSOFT": "MSFT",
        "NVIDIA": "NVDA",
        "AMAZON": "AMZN",
        "GOOGLE": "GOOGL",
        "S&P 500": "^GSPC"
    }
}


# ============================================================
# 4. DATA COLLECTION
# ============================================================

@st.cache_data(ttl=300)
def get_stock_data(ticker, period):

    data = yf.download(
        ticker,
        period=period,
        interval="1d",
        auto_adjust=True,
        progress=False
    )

    # Handle multi-level column names from yfinance.
    if isinstance(data.columns, pd.MultiIndex):
        data.columns = data.columns.get_level_values(0)

    return data.dropna()


# ============================================================
# 5. SIDEBAR AND NAVIGATION
# ============================================================

with st.sidebar:

    st.markdown("# ⚡ VOLTEX")
    st.caption("MARKET INTELLIGENCE TERMINAL")

    st.divider()

    st.subheader("Navigation")

    page = st.radio(
        "Select Section",
        [
            "Market Overview",
            "Market Insights",
            "Predictive Intelligence"
        ]
    )

    st.divider()

    st.subheader("Market Selection")

    market = st.selectbox(
        "Choose Market",
        list(STOCKS.keys())
    )

    stock_name = st.selectbox(
        "Choose Stock",
        list(STOCKS[market].keys())
    )

    ticker = STOCKS[market][stock_name]

    st.divider()

    st.subheader("Chart Settings")

    period = st.selectbox(
        "Historical Period",
        ["1mo", "3mo", "6mo", "1y", "2y", "5y"],
        index=3
    )

    st.divider()

    st.caption("VOLTEX v1.0")


# ============================================================
# 6. DASHBOARD HEADER
# ============================================================

st.markdown(
    "<h1 style='color:#00D68F;'>⚡ VOLTEX</h1>",
    unsafe_allow_html=True
)

st.caption("STOCK MARKET INTELLIGENCE PLATFORM")

st.divider()

st.subheader(f"{stock_name} | {ticker}")

st.caption(
    f"Market: {market} | Selected section: {page}"
)


# ============================================================
# 7. FETCH DATA
# ============================================================

with st.spinner("Fetching market data..."):

    try:
        stock_data = get_stock_data(ticker, period)

        if stock_data.empty:
            st.error("No stock data was returned. Please try another stock or period.")
            st.stop()

        if page == "Market Overview" and len(stock_data) < 2:
            st.error("Not enough historical data to calculate daily change.")
            st.stop()

    except Exception as error:
        st.error(f"Data retrieval failed: {error}")
        st.stop()


# ============================================================
# 8. CURRENCY SETTING
# ============================================================

currency = "₹" if market == "Indian Market" else "$"


# ============================================================
# 9. MARKET OVERVIEW PAGE
# ============================================================

if page == "Market Overview":

    st.subheader("Market Overview")

    # Retrieve one year of data for the 52-week range.
    with st.spinner("Calculating market metrics..."):

        yearly_data = get_stock_data(ticker, "1y")

    if yearly_data.empty:
        st.error("Unable to retrieve yearly data.")
        st.stop()

    # Calculate latest market metrics.
    latest_close = float(stock_data["Close"].iloc[-1])

    previous_close = float(stock_data["Close"].iloc[-2])

    daily_change = latest_close - previous_close

    daily_change_percent = (
        daily_change / previous_close
    ) * 100 if previous_close != 0 else 0

    latest_volume = int(stock_data["Volume"].iloc[-1])

    high_52_week = float(yearly_data["High"].max())

    low_52_week = float(yearly_data["Low"].min())

    # Display metric cards.
    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Latest Available Close",
        f"{currency}{latest_close:,.2f}",
        f"{daily_change_percent:+.2f}%"
    )

    col2.metric(
        "Daily Change",
        f"{currency}{daily_change:,.2f}"
    )

    col3.metric(
        "Latest Volume",
        f"{latest_volume:,}"
    )

    col4.metric(
        "52-Week Range",
        f"{currency}{low_52_week:,.2f} – {currency}{high_52_week:,.2f}"
    )

    # --------------------------------------------------------
    # CANDLESTICK AND VOLUME CHART
    # --------------------------------------------------------

    st.subheader("Price Action & Trading Volume")

    fig = make_subplots(
        rows=2,
        cols=1,
        shared_xaxes=True,
        vertical_spacing=0.06,
        row_heights=[0.75, 0.25],
        subplot_titles=(
            "Price Movement",
            "Trading Volume"
        )
    )

    # Candlestick chart.
    fig.add_trace(
        go.Candlestick(
            x=stock_data.index,
            open=stock_data["Open"],
            high=stock_data["High"],
            low=stock_data["Low"],
            close=stock_data["Close"],
            name="Price",
            increasing_line_color="#00D68F",
            decreasing_line_color="#FF6B6B"
        ),
        row=1,
        col=1
    )

    # Green volume bar for an up session.
    # Red volume bar for a down session.
    volume_colors = [
        "#00D68F" if close >= open_price else "#FF6B6B"
        for close, open_price in zip(
            stock_data["Close"],
            stock_data["Open"]
        )
    ]

    # Volume chart.
    fig.add_trace(
        go.Bar(
            x=stock_data.index,
            y=stock_data["Volume"],
            marker_color=volume_colors,
            name="Volume"
        ),
        row=2,
        col=1
    )

    # Chart appearance.
    fig.update_layout(
        height=650,
        template="plotly_dark",
        paper_bgcolor="#0B1110",
        plot_bgcolor="#101A17",
        font=dict(color="#DCE8E2"),
        margin=dict(l=20, r=20, t=50, b=20),
        xaxis_rangeslider_visible=False,
        showlegend=False,
        hovermode="x unified"
    )

    fig.update_xaxes(
        showgrid=True,
        gridcolor="#23352E"
    )

    fig.update_yaxes(
        showgrid=True,
        gridcolor="#23352E"
    )

    st.plotly_chart(
        fig,
        width="stretch"
    )

    # --------------------------------------------------------
    # HISTORICAL DATA TABLE
    # --------------------------------------------------------

    with st.expander("View Historical Stock Data"):

        st.dataframe(
            stock_data.sort_index(ascending=False),
            width="stretch"
        )


# ============================================================
# 10. MARKET INSIGHTS PAGE
# ============================================================

elif page == "Market Insights":

    st.subheader("Historical Market Insights")

    st.write(
        f"Historical performance analysis for {stock_name} "
        f"({ticker}) during 2026."
    )

    # Fetch enough data to include the 2026 calendar year.
    with st.spinner("Analysing historical market performance..."):

        try:
            insights_data = get_stock_data(ticker, "2y")

            if insights_data.empty:
                st.error("No historical data available for analysis.")
                st.stop()

            results = analyze_year(
                insights_data,
                year=2026
            )

        except ValueError as error:
            st.warning(str(error))
            st.stop()

        except Exception as error:
            st.error(f"Unable to calculate market insights: {error}")
            st.stop()

    # --------------------------------------------------------
    # PRICE EXTREMES
    # --------------------------------------------------------

    st.markdown("### Price Extremes")

    col1, col2 = st.columns(2)

    col1.metric(
        "Highest Intraday Price",
        f"{currency}{results['highest_price']:,.2f}"
    )

    col1.caption(
        f"Date: {results['highest_date'].strftime('%d %B %Y')}"
    )

    col2.metric(
        "Lowest Intraday Price",
        f"{currency}{results['lowest_price']:,.2f}"
    )

    col2.caption(
        f"Date: {results['lowest_date'].strftime('%d %B %Y')}"
    )

    st.divider()

    # --------------------------------------------------------
    # TRADING VOLUME
    # --------------------------------------------------------

    st.markdown("### Trading Activity")

    st.metric(
        "Highest Trading Volume",
        f"{results['highest_volume']:,.0f}"
    )

    st.caption(
        "Date: "
        + results["highest_volume_date"].strftime("%d %B %Y")
    )

    st.info(
        "Trading volume represents the number of shares traded. "
        "It does not independently tell us whether buying or selling "
        "pressure was greater."
    )

    st.divider()

    # --------------------------------------------------------
    # BEST AND WORST TRADING DAYS
    # --------------------------------------------------------

    st.markdown("### Daily Performance")

    col1, col2 = st.columns(2)

    col1.metric(
        "Best Trading Day",
        f"{results['best_return']:+.2f}%"
    )

    col1.caption(
        f"Date: {results['best_day'].strftime('%d %B %Y')}"
    )

    col2.metric(
        "Worst Trading Day",
        f"{results['worst_return']:+.2f}%"
    )

    col2.caption(
        f"Date: {results['worst_day'].strftime('%d %B %Y')}"
    )

    st.divider()

    # --------------------------------------------------------
    # MONTHLY RETURNS
    # --------------------------------------------------------

    st.markdown("### Monthly Returns")

    monthly_returns = results["monthly_returns"].dropna()

    if monthly_returns.empty:

        st.info("Not enough monthly data to calculate monthly returns.")

    else:

        monthly_chart = go.Figure()

        monthly_colors = [
            "#00D68F" if value >= 0 else "#FF6B6B"
            for value in monthly_returns.values
        ]

        monthly_chart.add_trace(
            go.Bar(
                x=monthly_returns.index.strftime("%b %Y"),
                y=monthly_returns.values,
                marker_color=monthly_colors,
                name="Monthly Return"
            )
        )

        monthly_chart.update_layout(
            height=400,
            template="plotly_dark",
            paper_bgcolor="#0B1110",
            plot_bgcolor="#101A17",
            font=dict(color="#DCE8E2"),
            yaxis_title="Return (%)",
            xaxis_title="Month",
            showlegend=False
        )

        monthly_chart.update_yaxes(
            zeroline=True,
            zerolinecolor="#DCE8E2",
            gridcolor="#23352E"
        )

        st.plotly_chart(
            monthly_chart,
            width="stretch"
        )

        st.dataframe(
            monthly_returns.rename("Monthly Return (%)").to_frame(),
            width="stretch"
        )


# ============================================================
# 11. PREDICTIVE INTELLIGENCE PAGE
# ============================================================

elif page == "Predictive Intelligence":

    st.subheader("Predictive Intelligence")

    st.markdown(
        "### Machine Learning Research & Development"
    )

    st.info(
        "The predictive modelling engine is not implemented yet. "
        "This section will become available after we build and "
        "evaluate our machine learning models."
    )

    st.markdown("#### Planned capabilities")

    st.markdown("""
    - Historical feature engineering
    - Technical indicators such as RSI, MACD and moving averages
    - Classification of future price movement
    - Logistic Regression and Random Forest models
    - Model evaluation and backtesting
    - Explainable AI using SHAP
    """)

    st.warning(
        "Any future model output will be an estimate, not a guaranteed "
        "prediction or a recommendation to buy or sell."
    )


# ============================================================
# 12. FOOTER
# ============================================================

st.divider()

st.caption(
    "VOLTEX | Educational Market Intelligence Project | "
    "Historical data via Yahoo Finance / yfinance. "
    "Not a guaranteed real-time exchange feed."
)