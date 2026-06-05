import streamlit as st
import pandas as pd
import numpy as np
from datetime import date, timedelta

try:
    import yfinance as yf
except Exception:
    yf = None


# ============================================================
# MARKET INTELLIGENCE SALES WORKBENCH
# Version 2
# ------------------------------------------------------------
# Professional Streamlit dashboard for Sales / Global Markets.
#
# Focus:
# - Market monitoring
# - Risk-return analytics
# - Opportunity screening
# - Product mapping
# - Client suitability
# - Sales desk briefing
# - Watchlist and risk flags
#
# This is not a trading algorithm and does not provide advice.
# ============================================================


st.set_page_config(
    page_title="Market Intelligence Sales Workbench",
    layout="wide",
    initial_sidebar_state="expanded"
)


# -----------------------------
# Professional CSS
# -----------------------------
st.markdown(
    """
    <style>
    :root {
        --navy: #071A2F;
        --blue: #113B67;
        --steel: #334155;
        --muted: #64748B;
        --bg: #F5F7FA;
        --card: #FFFFFF;
        --border: #E2E8F0;
        --green-bg: #ECFDF3;
        --green-text: #027A48;
        --amber-bg: #FFFAEB;
        --amber-text: #B54708;
        --red-bg: #FEF3F2;
        --red-text: #B42318;
        --blue-bg: #EFF6FF;
        --blue-text: #1D4ED8;
    }

    .main {
        background-color: var(--bg);
    }

    .block-container {
        padding-top: 2rem;
        padding-bottom: 2.5rem;
        max-width: 1550px;
    }

    h1, h2, h3 {
        color: #0F172A;
        letter-spacing: -0.02em;
    }

    .hero {
        background: linear-gradient(135deg, #071A2F 0%, #0B2545 50%, #113B67 100%);
        padding: 34px 38px;
        border-radius: 24px;
        margin-bottom: 24px;
        box-shadow: 0 18px 40px rgba(15,23,42,0.18);
        border: 1px solid rgba(255,255,255,0.10);
    }

    .hero-title {
        color: white;
        font-size: 38px;
        font-weight: 800;
        margin-bottom: 8px;
    }

    .hero-subtitle {
        color: #CBD5E1;
        font-size: 16px;
        max-width: 980px;
        line-height: 1.55;
    }

    .section-card {
        background-color: var(--card);
        padding: 24px;
        border-radius: 20px;
        border: 1px solid var(--border);
        box-shadow: 0 6px 22px rgba(15,23,42,0.06);
        margin-bottom: 22px;
    }

    .insight-card {
        background-color: var(--card);
        padding: 20px;
        border-radius: 18px;
        border: 1px solid var(--border);
        box-shadow: 0 4px 16px rgba(15,23,42,0.05);
        min-height: 135px;
    }

    .small-label {
        font-size: 12px;
        text-transform: uppercase;
        color: var(--muted);
        letter-spacing: 0.08em;
        font-weight: 700;
        margin-bottom: 5px;
    }

    .big-number {
        color: #0F172A;
        font-size: 26px;
        font-weight: 800;
    }

    .muted-text {
        color: var(--muted);
        font-size: 14px;
        line-height: 1.5;
    }

    .badge {
        padding: 7px 12px;
        border-radius: 999px;
        font-weight: 700;
        font-size: 12px;
        display: inline-block;
        border: 1px solid rgba(0,0,0,0.04);
        margin: 2px 2px;
    }

    .badge-green {
        background-color: var(--green-bg);
        color: var(--green-text);
    }

    .badge-amber {
        background-color: var(--amber-bg);
        color: var(--amber-text);
    }

    .badge-red {
        background-color: var(--red-bg);
        color: var(--red-text);
    }

    .badge-blue {
        background-color: var(--blue-bg);
        color: var(--blue-text);
    }

    .desk-note {
        background-color: #071A2F;
        color: white;
        padding: 24px;
        border-radius: 20px;
        line-height: 1.65;
        border: 1px solid rgba(255,255,255,0.12);
        box-shadow: 0 12px 26px rgba(15,23,42,0.18);
    }

    .desk-note p, .desk-note li {
        color: #E5E7EB;
    }

    .desk-note strong {
        color: white;
    }

    .footer-note {
        color: var(--muted);
        font-size: 12px;
        line-height: 1.45;
        margin-top: 18px;
    }

    [data-testid="stMetricValue"] {
        font-size: 24px;
        font-weight: 800;
    }

    [data-testid="stMetricLabel"] {
        color: var(--muted);
        font-weight: 600;
    }
    </style>
    """,
    unsafe_allow_html=True
)


# -----------------------------
# Asset universe
# -----------------------------
ASSET_UNIVERSE = {
    "S&P 500": {"ticker": "^GSPC", "asset_class": "Equity Index", "region": "United States"},
    "Nasdaq 100": {"ticker": "^NDX", "asset_class": "Equity Index", "region": "United States"},
    "Russell 2000": {"ticker": "^RUT", "asset_class": "Equity Index", "region": "United States"},
    "Euro Stoxx 50": {"ticker": "^STOXX50E", "asset_class": "Equity Index", "region": "Europe"},
    "CAC 40": {"ticker": "^FCHI", "asset_class": "Equity Index", "region": "France"},
    "DAX": {"ticker": "^GDAXI", "asset_class": "Equity Index", "region": "Germany"},
    "FTSE 100": {"ticker": "^FTSE", "asset_class": "Equity Index", "region": "United Kingdom"},
    "Nikkei 225": {"ticker": "^N225", "asset_class": "Equity Index", "region": "Japan"},
    "Apple": {"ticker": "AAPL", "asset_class": "Single Stock", "region": "United States"},
    "Microsoft": {"ticker": "MSFT", "asset_class": "Single Stock", "region": "United States"},
    "Nvidia": {"ticker": "NVDA", "asset_class": "Single Stock", "region": "United States"},
    "Amazon": {"ticker": "AMZN", "asset_class": "Single Stock", "region": "United States"},
    "Tesla": {"ticker": "TSLA", "asset_class": "Single Stock", "region": "United States"},
    "LVMH": {"ticker": "MC.PA", "asset_class": "Single Stock", "region": "France"},
    "TotalEnergies": {"ticker": "TTE.PA", "asset_class": "Single Stock", "region": "France"},
    "Airbus": {"ticker": "AIR.PA", "asset_class": "Single Stock", "region": "Europe"},
    "Brent Crude": {"ticker": "BZ=F", "asset_class": "Commodity", "region": "Global"},
    "Gold": {"ticker": "GC=F", "asset_class": "Commodity", "region": "Global"},
    "Silver": {"ticker": "SI=F", "asset_class": "Commodity", "region": "Global"},
    "EUR/USD": {"ticker": "EURUSD=X", "asset_class": "FX", "region": "Global"},
    "GBP/USD": {"ticker": "GBPUSD=X", "asset_class": "FX", "region": "Global"},
    "USD/JPY": {"ticker": "JPY=X", "asset_class": "FX", "region": "Global"},
    "Bitcoin": {"ticker": "BTC-USD", "asset_class": "Digital Asset", "region": "Global"},
    "Ethereum": {"ticker": "ETH-USD", "asset_class": "Digital Asset", "region": "Global"}
}


CLIENT_PROFILES = {
    "Conservative": {
        "description": "Capital preservation oriented client. Focus on downside risk, volatility control and defensive structures.",
        "max_volatility": 0.18,
        "max_drawdown": -0.18,
        "eligible_products": ["Capital Protected Note", "Defensive Autocall", "Investment Grade Credit", "Low Volatility Index Exposure"],
        "avoid": ["High beta single stocks", "High volatility crypto exposure", "Leveraged products"]
    },
    "Balanced": {
        "description": "Moderate risk profile. The client can accept market fluctuations in exchange for enhanced yield or diversified exposure.",
        "max_volatility": 0.30,
        "max_drawdown": -0.30,
        "eligible_products": ["Autocall", "Yield Enhancement Note", "Index Certificate", "Diversified Basket"],
        "avoid": ["Highly leveraged products", "Very concentrated single-name exposure"]
    },
    "Growth": {
        "description": "Performance-seeking client. The client accepts higher volatility to capture thematic or directional opportunities.",
        "max_volatility": 0.55,
        "max_drawdown": -0.50,
        "eligible_products": ["Participation Note", "Thematic Basket", "Tracker Certificate", "Controlled-Risk Directional Exposure"],
        "avoid": ["Unhedged leverage without clear stop-loss or risk framework"]
    }
}


PRODUCT_RULES = [
    {
        "product": "Capital Protected Note",
        "conditions": lambda r: r["Annualized Volatility"] <= 0.20 and r["Trend"] in ["Positive", "Neutral"],
        "rationale": "Suitable when the client wants market exposure with strong downside mitigation."
    },
    {
        "product": "Defensive Autocall",
        "conditions": lambda r: r["Annualized Volatility"] <= 0.28 and r["Maximum Drawdown"] > -0.30,
        "rationale": "Relevant for clients seeking conditional yield with moderate underlying risk."
    },
    {
        "product": "Yield Enhancement Note",
        "conditions": lambda r: r["Annualized Volatility"] <= 0.35 and r["Trend"] != "Severe Downtrend",
        "rationale": "Can monetize moderate volatility while keeping a structured payoff."
    },
    {
        "product": "Participation Note",
        "conditions": lambda r: r["Trend"] == "Positive" and r["Momentum"] > 0,
        "rationale": "Relevant when the market view is constructive and the client wants upside participation."
    },
    {
        "product": "Thematic Basket",
        "conditions": lambda r: r["Asset Class"] in ["Single Stock", "Digital Asset"] and r["Opportunity Score"] > 0,
        "rationale": "Useful for growth-oriented discussions around a clear market theme."
    },
    {
        "product": "Tracker Certificate",
        "conditions": lambda r: r["Trend"] == "Positive" and r["Annualized Volatility"] <= 0.45,
        "rationale": "Simple exposure when the client accepts directional risk and wants transparency."
    },
    {
        "product": "Watchlist Only",
        "conditions": lambda r: True,
        "rationale": "Keep under review when risk, trend or suitability conditions are not strong enough."
    }
]


# -----------------------------
# Data loading
# -----------------------------
@st.cache_data(show_spinner=False)
def generate_synthetic_data(tickers, start_date, end_date):
    dates = pd.date_range(start=start_date, end=end_date, freq="B")
    rng = np.random.default_rng(11)
    data = {}

    for ticker in tickers:
        n = len(dates)
        drift = rng.uniform(0.00003, 0.00055)
        vol = rng.uniform(0.007, 0.026)
        returns = rng.normal(drift, vol, n)
        data[ticker] = 100 * np.exp(np.cumsum(returns))

    return pd.DataFrame(data, index=dates)


@st.cache_data(show_spinner=False)
def load_market_data(tickers, start_date, end_date):
    if yf is None:
        return generate_synthetic_data(tuple(tickers), start_date, end_date), "Synthetic demo data"

    try:
        raw = yf.download(
            tickers=list(tickers),
            start=start_date,
            end=end_date,
            auto_adjust=True,
            progress=False,
            group_by="column"
        )

        if raw.empty:
            return generate_synthetic_data(tuple(tickers), start_date, end_date), "Synthetic demo data"

        if isinstance(raw.columns, pd.MultiIndex):
            prices = raw["Close"].copy()
        else:
            prices = raw[["Close"]].copy()
            prices.columns = list(tickers)

        prices = prices.ffill().dropna(axis=1, how="all").dropna(how="all")

        if prices.empty:
            return generate_synthetic_data(tuple(tickers), start_date, end_date), "Synthetic demo data"

        return prices, "Yahoo Finance"

    except Exception:
        return generate_synthetic_data(tuple(tickers), start_date, end_date), "Synthetic demo data"


# -----------------------------
# Analytics
# -----------------------------
def max_drawdown(series):
    running_peak = series.cummax()
    drawdown = series / running_peak - 1
    return drawdown.min()


def safe_return(series, periods):
    if len(series) <= periods:
        return np.nan
    return series.iloc[-1] / series.iloc[-periods] - 1


def percentile_score(series, higher_is_better=True):
    ranked = series.rank(pct=True)
    if not higher_is_better:
        ranked = 1 - ranked
    return ranked.fillna(0.5)


def compute_analytics(prices, metadata):
    rows = []

    for asset_name, info in metadata.items():
        ticker = info["ticker"]
        if ticker not in prices.columns:
            continue

        series = prices[ticker].dropna()
        if len(series) < 70:
            continue

        returns = series.pct_change().dropna()
        current_year = series.index[-1].year
        ytd_base = series[series.index.year == current_year].iloc[0]

        perf_1d = safe_return(series, 1)
        perf_1w = safe_return(series, 5)
        perf_1m = safe_return(series, 21)
        perf_3m = safe_return(series, 63)
        perf_6m = safe_return(series, 126)
        perf_ytd = series.iloc[-1] / ytd_base - 1

        vol = returns.std() * np.sqrt(252)
        downside_vol = returns[returns < 0].std() * np.sqrt(252)
        dd = max_drawdown(series)

        ma20 = series.rolling(20).mean().iloc[-1]
        ma50 = series.rolling(50).mean().iloc[-1]
        ma100 = series.rolling(100).mean().iloc[-1] if len(series) >= 100 else np.nan
        ma200 = series.rolling(200).mean().iloc[-1] if len(series) >= 200 else np.nan

        if ma20 > ma50 and (pd.isna(ma100) or ma50 > ma100):
            trend = "Positive"
        elif ma20 < ma50 and (pd.isna(ma100) or ma50 < ma100):
            trend = "Negative"
        else:
            trend = "Neutral"

        trend_strength = ma20 / ma50 - 1 if ma50 != 0 else np.nan

        hit_ratio_1m = (returns.tail(21) > 0).mean() if len(returns) >= 21 else np.nan
        realized_skew = returns.skew()
        realized_kurtosis = returns.kurtosis()

        momentum = (
            0.20 * np.nan_to_num(perf_1m) +
            0.30 * np.nan_to_num(perf_3m) +
            0.30 * np.nan_to_num(perf_6m) +
            0.20 * np.nan_to_num(perf_ytd)
        )

        risk_penalty = 0.55 * np.nan_to_num(vol) + 0.30 * abs(np.nan_to_num(dd)) + 0.15 * np.nan_to_num(downside_vol)
        trend_bonus = 0.04 if trend == "Positive" else (-0.04 if trend == "Negative" else 0.0)
        opportunity_score = 100 * (momentum - 0.35 * risk_penalty + trend_bonus)

        if dd <= -0.45:
            risk_regime = "High risk"
        elif vol >= 0.35 or dd <= -0.30:
            risk_regime = "Elevated risk"
        elif vol <= 0.18 and dd > -0.20:
            risk_regime = "Defensive"
        else:
            risk_regime = "Moderate"

        rows.append({
            "Asset": asset_name,
            "Ticker": ticker,
            "Asset Class": info["asset_class"],
            "Region": info["region"],
            "Last Price": series.iloc[-1],
            "1D Performance": perf_1d,
            "1W Performance": perf_1w,
            "1M Performance": perf_1m,
            "3M Performance": perf_3m,
            "6M Performance": perf_6m,
            "YTD Performance": perf_ytd,
            "Annualized Volatility": vol,
            "Downside Volatility": downside_vol,
            "Maximum Drawdown": dd,
            "Moving Average 20D": ma20,
            "Moving Average 50D": ma50,
            "Moving Average 100D": ma100,
            "Moving Average 200D": ma200,
            "Trend": trend,
            "Trend Strength": trend_strength,
            "Positive Days 1M": hit_ratio_1m,
            "Skewness": realized_skew,
            "Kurtosis": realized_kurtosis,
            "Momentum": momentum,
            "Risk Regime": risk_regime,
            "Opportunity Score": opportunity_score
        })

    df = pd.DataFrame(rows)
    if df.empty:
        return df

    df["Momentum Percentile"] = percentile_score(df["Momentum"], True)
    df["Risk Percentile"] = percentile_score(df["Annualized Volatility"], False)
    df["Drawdown Percentile"] = percentile_score(df["Maximum Drawdown"], True)
    df["Composite Score"] = (
        0.45 * df["Momentum Percentile"] +
        0.30 * df["Risk Percentile"] +
        0.25 * df["Drawdown Percentile"]
    ) * 100

    df = df.sort_values("Composite Score", ascending=False)
    df["Rank"] = range(1, len(df) + 1)

    return df


def get_suitability(row, profile_name):
    profile = CLIENT_PROFILES[profile_name]
    vol_ok = row["Annualized Volatility"] <= profile["max_volatility"]
    dd_ok = row["Maximum Drawdown"] >= profile["max_drawdown"]
    trend_ok = row["Trend"] in ["Positive", "Neutral"]

    if vol_ok and dd_ok and trend_ok and row["Composite Score"] >= 60:
        return "Eligible"
    if vol_ok and dd_ok:
        return "Review"
    return "Restricted"


def recommended_product(row):
    for rule in PRODUCT_RULES:
        if rule["conditions"](row):
            return rule["product"], rule["rationale"]
    return "Watchlist Only", "Keep under review."


def risk_flags(row):
    flags = []
    if row["Annualized Volatility"] > 0.35:
        flags.append("High volatility")
    if row["Maximum Drawdown"] < -0.35:
        flags.append("Material drawdown")
    if row["Trend"] == "Negative":
        flags.append("Negative trend")
    if row["Positive Days 1M"] < 0.40:
        flags.append("Weak short-term breadth")
    if row["Kurtosis"] > 8:
        flags.append("Tail-risk profile")
    if not flags:
        flags.append("No major flag")
    return ", ".join(flags)


def badge(label):
    if label in ["Eligible", "Positive", "Defensive", "No major flag"]:
        style = "badge-green"
    elif label in ["Review", "Neutral", "Moderate", "Elevated risk"]:
        style = "badge-amber"
    elif label in ["Restricted", "Negative", "High risk"]:
        style = "badge-red"
    else:
        style = "badge-blue"
    return f'<span class="badge {style}">{label}</span>'


def pct(x):
    if pd.isna(x):
        return "n/a"
    return f"{x * 100:,.2f}%"


def num(x):
    if pd.isna(x):
        return "n/a"
    return f"{x:,.2f}"


def create_market_brief(df, profile_name):
    top = df.iloc[0]
    best_ytd = df.loc[df["YTD Performance"].idxmax()]
    lowest_vol = df.loc[df["Annualized Volatility"].idxmin()]
    risk_asset = df.loc[df["Maximum Drawdown"].idxmin()]
    eligible_count = (df["Suitability"] == "Eligible").sum()
    restricted_count = (df["Suitability"] == "Restricted").sum()

    brief = f"""
**Desk Briefing Summary**

The current screen identifies **{top['Asset']}** as the highest-ranked opportunity based on the composite score framework. The strongest year-to-date performer is **{best_ytd['Asset']}**, while **{lowest_vol['Asset']}** currently displays the lowest realized volatility within the selected universe.

For the selected **{profile_name.lower()}** client profile, **{eligible_count}** assets are classified as eligible, while **{restricted_count}** assets are restricted based on the simplified risk and suitability filters.

From a Sales perspective, the priority should be to focus on assets combining acceptable risk, positive or neutral trend configuration and a clear product angle. Assets with elevated volatility, material drawdown or negative trend should remain on watchlist unless the client explicitly has a high-risk mandate.

The main risk outlier in the current universe is **{risk_asset['Asset']}**, with a maximum drawdown of **{risk_asset['Maximum Drawdown'] * 100:.2f}%** over the selected period.
"""
    return brief.strip()


# -----------------------------
# Sidebar
# -----------------------------
with st.sidebar:
    st.markdown("## Configuration")

    asset_classes = sorted(set(v["asset_class"] for v in ASSET_UNIVERSE.values()))
    selected_classes = st.multiselect(
        "Asset classes",
        options=asset_classes,
        default=asset_classes
    )

    available_assets = [
        asset for asset, info in ASSET_UNIVERSE.items()
        if info["asset_class"] in selected_classes
    ]

    selected_assets = st.multiselect(
        "Investment universe",
        options=available_assets,
        default=[a for a in [
            "S&P 500", "Nasdaq 100", "Euro Stoxx 50", "CAC 40", "DAX",
            "Gold", "Brent Crude", "EUR/USD", "Nvidia", "LVMH", "TotalEnergies"
        ] if a in available_assets]
    )

    profile_name = st.selectbox(
        "Client risk profile",
        options=list(CLIENT_PROFILES.keys()),
        index=1
    )

    lookback_months = st.slider(
        "Market history",
        min_value=6,
        max_value=36,
        value=12,
        step=3
    )

    minimum_score = st.slider(
        "Minimum composite score displayed",
        min_value=0,
        max_value=100,
        value=0,
        step=5
    )

    st.markdown("---")
    st.markdown("## Positioning")
    st.caption(
        "This workbench is designed as a Sales desk preparation tool: market intelligence, suitability review, product mapping and risk monitoring."
    )


# -----------------------------
# Header
# -----------------------------
st.markdown(
    """
    <div class="hero">
        <div class="hero-title">Market Intelligence Sales Workbench</div>
        <div class="hero-subtitle">
            A professional Sales-oriented dashboard for market screening, risk-return analysis, simplified client suitability, 
            product mapping and desk briefing preparation.
        </div>
    </div>
    """,
    unsafe_allow_html=True
)


if not selected_assets:
    st.warning("Select at least one asset in the sidebar.")
    st.stop()

selected_metadata = {asset: ASSET_UNIVERSE[asset] for asset in selected_assets}
tickers = [info["ticker"] for info in selected_metadata.values()]

end_date = date.today()
start_date = end_date - timedelta(days=int(lookback_months * 30.5))

with st.spinner("Loading market data and computing analytics..."):
    prices, data_source = load_market_data(tuple(tickers), start_date, end_date)
    analytics = compute_analytics(prices, selected_metadata)

if analytics.empty:
    st.error("The analytics table could not be computed. Please select more assets or increase the market history.")
    st.stop()

analytics["Suitability"] = analytics.apply(lambda row: get_suitability(row, profile_name), axis=1)
products = analytics.apply(lambda row: recommended_product(row), axis=1)
analytics["Product Angle"] = [p[0] for p in products]
analytics["Product Rationale"] = [p[1] for p in products]
analytics["Risk Flags"] = analytics.apply(risk_flags, axis=1)

filtered = analytics[analytics["Composite Score"] >= minimum_score].copy()

profile = CLIENT_PROFILES[profile_name]


# -----------------------------
# Client profile and desk summary
# -----------------------------
st.markdown('<div class="section-card">', unsafe_allow_html=True)
col1, col2, col3 = st.columns([2.2, 1, 1.4])

with col1:
    st.markdown("### Client and Sales Context")
    st.write(profile["description"])
    st.markdown(
        f'<div class="muted-text">Data source: {data_source}. Universe size: {len(analytics)} assets. Selected profile: {profile_name}.</div>',
        unsafe_allow_html=True
    )

with col2:
    st.markdown('<div class="small-label">Volatility cap</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="big-number">{profile["max_volatility"] * 100:.0f}%</div>', unsafe_allow_html=True)

with col3:
    st.markdown('<div class="small-label">Eligible product families</div>', unsafe_allow_html=True)
    st.write(", ".join(profile["eligible_products"]))

st.markdown('</div>', unsafe_allow_html=True)


# -----------------------------
# Executive KPIs
# -----------------------------
top = analytics.iloc[0]
best_ytd = analytics.loc[analytics["YTD Performance"].idxmax()]
lowest_vol = analytics.loc[analytics["Annualized Volatility"].idxmin()]
eligible_count = int((analytics["Suitability"] == "Eligible").sum())

k1, k2, k3, k4 = st.columns(4)
with k1:
    st.metric("Top ranked asset", top["Asset"], f"Composite {top['Composite Score']:.1f}")
with k2:
    st.metric("Best YTD performer", best_ytd["Asset"], pct(best_ytd["YTD Performance"]))
with k3:
    st.metric("Lowest volatility", lowest_vol["Asset"], pct(lowest_vol["Annualized Volatility"]))
with k4:
    st.metric("Eligible assets", eligible_count, f"out of {len(analytics)}")


# -----------------------------
# Tabs
# -----------------------------
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "Executive Briefing",
    "Opportunity Screener",
    "Risk and Performance",
    "Product Mapping",
    "Watchlist"
])


with tab1:
    st.markdown("## Sales Desk Briefing")

    st.markdown('<div class="desk-note">', unsafe_allow_html=True)
    st.markdown(create_market_brief(analytics, profile_name))
    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown("### Key Market Observations")

    obs1, obs2, obs3 = st.columns(3)

    with obs1:
        positive_count = int((analytics["Trend"] == "Positive").sum())
        st.markdown('<div class="insight-card">', unsafe_allow_html=True)
        st.markdown('<div class="small-label">Trend breadth</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="big-number">{positive_count}/{len(analytics)}</div>', unsafe_allow_html=True)
        st.markdown('<div class="muted-text">Number of assets currently displaying a positive trend configuration.</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with obs2:
        avg_vol = analytics["Annualized Volatility"].mean()
        st.markdown('<div class="insight-card">', unsafe_allow_html=True)
        st.markdown('<div class="small-label">Average volatility</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="big-number">{avg_vol * 100:.1f}%</div>', unsafe_allow_html=True)
        st.markdown('<div class="muted-text">Average realized annualized volatility across the selected universe.</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with obs3:
        restricted_count = int((analytics["Suitability"] == "Restricted").sum())
        st.markdown('<div class="insight-card">', unsafe_allow_html=True)
        st.markdown('<div class="small-label">Restricted assets</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="big-number">{restricted_count}</div>', unsafe_allow_html=True)
        st.markdown('<div class="muted-text">Assets excluded by the simplified profile-based risk filter.</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

    st.markdown("### Top Ideas for Client Discussion")
    top_ideas = analytics.head(5)[[
        "Rank", "Asset", "Asset Class", "Region", "Composite Score", "Trend", "Risk Regime", "Suitability", "Product Angle"
    ]].copy()
    top_ideas["Composite Score"] = top_ideas["Composite Score"].map(lambda x: f"{x:.1f}")
    st.dataframe(top_ideas, use_container_width=True, hide_index=True)


with tab2:
    st.markdown("## Opportunity Screener")

    display = filtered[[
        "Rank", "Asset", "Ticker", "Asset Class", "Region", "Last Price",
        "1D Performance", "1W Performance", "1M Performance", "3M Performance", "6M Performance",
        "YTD Performance", "Annualized Volatility", "Maximum Drawdown", "Trend",
        "Risk Regime", "Composite Score", "Suitability", "Product Angle"
    ]].copy()

    for col in [
        "1D Performance", "1W Performance", "1M Performance", "3M Performance",
        "6M Performance", "YTD Performance", "Annualized Volatility", "Maximum Drawdown"
    ]:
        display[col] = display[col].apply(pct)

    display["Last Price"] = display["Last Price"].apply(num)
    display["Composite Score"] = display["Composite Score"].map(lambda x: f"{x:.1f}")

    st.dataframe(display, use_container_width=True, hide_index=True)

    st.markdown("### Normalized Performance")
    chart_assets = st.multiselect(
        "Assets displayed in the normalized chart",
        options=analytics["Asset"].tolist(),
        default=analytics["Asset"].head(min(5, len(analytics))).tolist()
    )

    if chart_assets:
        chart_tickers = [analytics.loc[analytics["Asset"] == a, "Ticker"].iloc[0] for a in chart_assets]
        chart_prices = prices[chart_tickers].dropna(how="all").ffill()
        chart_prices = chart_prices / chart_prices.iloc[0] * 100
        chart_prices.columns = chart_assets
        st.line_chart(chart_prices, use_container_width=True)


with tab3:
    st.markdown("## Risk and Performance Analytics")

    c1, c2 = st.columns(2)

    with c1:
        st.markdown("### Composite Score Ranking")
        score_chart = analytics.set_index("Asset")["Composite Score"].sort_values()
        st.bar_chart(score_chart, use_container_width=True)

    with c2:
        st.markdown("### Risk / Return Map")
        rr = analytics[["Asset", "Annualized Volatility", "YTD Performance", "Composite Score"]].copy()
        rr["Annualized Volatility"] = rr["Annualized Volatility"] * 100
        rr["YTD Performance"] = rr["YTD Performance"] * 100
        st.scatter_chart(
            rr,
            x="Annualized Volatility",
            y="YTD Performance",
            size="Composite Score",
            color="Composite Score",
            use_container_width=True
        )

    st.markdown("### Risk Diagnostics")

    risk_table = analytics[[
        "Asset", "Asset Class", "Annualized Volatility", "Downside Volatility", "Maximum Drawdown",
        "Positive Days 1M", "Skewness", "Kurtosis", "Risk Regime", "Risk Flags"
    ]].copy()

    for col in ["Annualized Volatility", "Downside Volatility", "Maximum Drawdown", "Positive Days 1M"]:
        risk_table[col] = risk_table[col].apply(pct)

    risk_table["Skewness"] = risk_table["Skewness"].map(lambda x: f"{x:.2f}")
    risk_table["Kurtosis"] = risk_table["Kurtosis"].map(lambda x: f"{x:.2f}")

    st.dataframe(risk_table, use_container_width=True, hide_index=True)


with tab4:
    st.markdown("## Product Mapping")

    st.write(
        "This section maps each underlying to a simplified product angle. "
        "The mapping is rule-based and intended for interview demonstration, not for investment advice."
    )

    product_table = analytics[[
        "Asset", "Asset Class", "Region", "Trend", "Risk Regime", "Suitability",
        "Product Angle", "Product Rationale", "Composite Score"
    ]].copy()
    product_table["Composite Score"] = product_table["Composite Score"].map(lambda x: f"{x:.1f}")

    st.dataframe(product_table, use_container_width=True, hide_index=True)

    st.markdown("### Product Distribution")
    product_counts = analytics["Product Angle"].value_counts()
    st.bar_chart(product_counts, use_container_width=True)

    st.markdown("### Profile Restrictions")
    restrictions = pd.DataFrame({
        "Client Profile": [profile_name],
        "Main Objective": [profile["description"]],
        "Preferred Product Families": [", ".join(profile["eligible_products"])],
        "Avoid": [", ".join(profile["avoid"])]
    })
    st.dataframe(restrictions, use_container_width=True, hide_index=True)


with tab5:
    st.markdown("## Watchlist and Monitoring")

    watchlist = analytics[
        (analytics["Suitability"] != "Eligible") |
        (analytics["Risk Flags"] != "No major flag") |
        (analytics["Trend"] == "Negative")
    ][[
        "Asset", "Ticker", "Asset Class", "Region", "Trend", "Risk Regime",
        "Suitability", "Risk Flags", "Maximum Drawdown", "Annualized Volatility", "Composite Score"
    ]].copy()

    watchlist["Maximum Drawdown"] = watchlist["Maximum Drawdown"].apply(pct)
    watchlist["Annualized Volatility"] = watchlist["Annualized Volatility"].apply(pct)
    watchlist["Composite Score"] = watchlist["Composite Score"].map(lambda x: f"{x:.1f}")

    st.dataframe(watchlist, use_container_width=True, hide_index=True)

    st.markdown("### Monitoring Rules")
    monitoring_rules = pd.DataFrame({
        "Rule": [
            "Volatility review",
            "Drawdown review",
            "Trend review",
            "Suitability review",
            "Product review"
        ],
        "Trigger": [
            "Annualized volatility above client profile cap",
            "Maximum drawdown below profile tolerance",
            "Trend changes from positive or neutral to negative",
            "Asset moves from eligible to review or restricted",
            "Product angle becomes watchlist only"
        ],
        "Sales Desk Action": [
            "Reassess whether the asset remains appropriate for client discussion",
            "Avoid presenting the exposure without downside mitigation",
            "Shift from directional exposure to defensive or conditional structure",
            "Escalate to additional suitability checks before discussion",
            "Keep on watchlist or search for a better underlying"
        ]
    })

    st.dataframe(monitoring_rules, use_container_width=True, hide_index=True)


# -----------------------------
# Export
# -----------------------------
st.markdown("## Export")

csv_data = analytics.to_csv(index=False).encode("utf-8")
st.download_button(
    label="Download full analytics as CSV",
    data=csv_data,
    file_name="market_intelligence_sales_workbench_v2_export.csv",
    mime="text/csv"
)

st.markdown(
    """
    <div class="footer-note">
        Disclaimer: this dashboard is a student project for educational and interview demonstration purposes. 
        It does not constitute financial advice, investment research, a portfolio recommendation, financial solicitation, 
        or a MiFID suitability assessment. Market data may be delayed or simulated when online data is unavailable.
    </div>
    """,
    unsafe_allow_html=True
)
