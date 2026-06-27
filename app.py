import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import warnings
warnings.filterwarnings("ignore")

# ─────────────────────────────────────────────
# PAGE CONFIG
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="UAC Care Transition Analytics | HHS",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─────────────────────────────────────────────
# CUSTOM CSS
# ─────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

* { font-family: 'Inter', sans-serif !important; }

/* Main background */
.stApp {
    background: linear-gradient(135deg, #0a0e1a 0%, #0d1528 50%, #0a0e1a 100%);
    color: #e2e8f0;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0d1528 0%, #111827 100%);
    border-right: 1px solid rgba(99,179,237,0.15);
}
[data-testid="stSidebar"] .stMarkdown h1,
[data-testid="stSidebar"] .stMarkdown h2,
[data-testid="stSidebar"] .stMarkdown h3 {
    color: #63b3ed !important;
}

/* Header banner */
.hero-banner {
    background: linear-gradient(135deg, #1a365d 0%, #2d3748 40%, #1a365d 100%);
    border: 1px solid rgba(99,179,237,0.3);
    border-radius: 16px;
    padding: 28px 36px;
    margin-bottom: 28px;
    position: relative;
    overflow: hidden;
}
.hero-banner::before {
    content: '';
    position: absolute;
    top: -50%;
    left: -50%;
    width: 200%;
    height: 200%;
    background: radial-gradient(circle, rgba(99,179,237,0.06) 0%, transparent 60%);
    animation: pulse 4s ease-in-out infinite;
}
@keyframes pulse {
    0%, 100% { opacity: 0.5; transform: scale(1); }
    50% { opacity: 1; transform: scale(1.05); }
}
.hero-title {
    font-size: 2rem;
    font-weight: 800;
    background: linear-gradient(135deg, #63b3ed, #90cdf4, #bee3f8);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    margin: 0;
    line-height: 1.2;
}
.hero-subtitle {
    font-size: 0.95rem;
    color: #a0aec0;
    margin-top: 6px;
    font-weight: 400;
}
.hero-badge {
    display: inline-block;
    background: rgba(99,179,237,0.15);
    border: 1px solid rgba(99,179,237,0.35);
    color: #63b3ed;
    padding: 3px 12px;
    border-radius: 20px;
    font-size: 0.75rem;
    font-weight: 600;
    margin-bottom: 8px;
    text-transform: uppercase;
    letter-spacing: 0.05em;
}

/* KPI Cards */
.kpi-card {
    background: linear-gradient(135deg, rgba(26,54,93,0.6) 0%, rgba(45,55,72,0.6) 100%);
    border: 1px solid rgba(99,179,237,0.2);
    border-radius: 14px;
    padding: 20px 22px;
    text-align: center;
    position: relative;
    overflow: hidden;
    transition: transform 0.2s, border-color 0.2s;
}
.kpi-card:hover {
    border-color: rgba(99,179,237,0.5);
}
.kpi-card::after {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 3px;
    border-radius: 14px 14px 0 0;
}
.kpi-card.blue::after { background: linear-gradient(90deg, #3182ce, #63b3ed); }
.kpi-card.green::after { background: linear-gradient(90deg, #38a169, #68d391); }
.kpi-card.orange::after { background: linear-gradient(90deg, #dd6b20, #f6ad55); }
.kpi-card.red::after { background: linear-gradient(90deg, #c53030, #fc8181); }
.kpi-card.purple::after { background: linear-gradient(90deg, #6b46c1, #b794f4); }

.kpi-value {
    font-size: 2.2rem;
    font-weight: 800;
    line-height: 1.1;
    margin-bottom: 4px;
}
.kpi-label {
    font-size: 0.78rem;
    color: #a0aec0;
    font-weight: 500;
    text-transform: uppercase;
    letter-spacing: 0.05em;
}
.kpi-delta {
    font-size: 0.82rem;
    font-weight: 600;
    margin-top: 6px;
}
.kpi-delta.up { color: #68d391; }
.kpi-delta.down { color: #fc8181; }
.kpi-delta.neutral { color: #a0aec0; }

/* Section headers */
.section-header {
    font-size: 1.15rem;
    font-weight: 700;
    color: #63b3ed;
    border-left: 3px solid #3182ce;
    padding-left: 12px;
    margin: 24px 0 14px 0;
    letter-spacing: 0.01em;
}

/* Alert cards */
.alert-card {
    border-radius: 10px;
    padding: 12px 16px;
    margin-bottom: 10px;
    font-size: 0.88rem;
    font-weight: 500;
    display: flex;
    align-items: flex-start;
    gap: 10px;
}
.alert-card.warning {
    background: rgba(236,153,75,0.12);
    border: 1px solid rgba(236,153,75,0.4);
    color: #f6ad55;
}
.alert-card.danger {
    background: rgba(245,101,101,0.12);
    border: 1px solid rgba(245,101,101,0.4);
    color: #fc8181;
}
.alert-card.success {
    background: rgba(72,187,120,0.12);
    border: 1px solid rgba(72,187,120,0.4);
    color: #68d391;
}
.alert-card.info {
    background: rgba(99,179,237,0.12);
    border: 1px solid rgba(99,179,237,0.4);
    color: #63b3ed;
}

/* Tab styling */
[data-testid="stTabs"] {
    gap: 0;
}
[data-testid="stTabs"] button {
    background: transparent !important;
    color: #718096 !important;
    font-weight: 500 !important;
    border-bottom: 2px solid transparent !important;
    transition: all 0.2s !important;
}
[data-testid="stTabs"] button[aria-selected="true"] {
    color: #63b3ed !important;
    border-bottom: 2px solid #3182ce !important;
}

/* Metric override */
[data-testid="stMetric"] {
    background: rgba(26,54,93,0.4);
    border: 1px solid rgba(99,179,237,0.15);
    border-radius: 10px;
    padding: 12px 16px;
}
[data-testid="stMetricLabel"] { color: #a0aec0 !important; }
[data-testid="stMetricValue"] { color: #e2e8f0 !important; }

/* Divider */
hr { border-color: rgba(99,179,237,0.15) !important; }

/* Plotly chart background */
.js-plotly-plot { border-radius: 12px; }

/* Scrollbar */
::-webkit-scrollbar { width: 6px; }
::-webkit-scrollbar-track { background: #0d1528; }
::-webkit-scrollbar-thumb { background: #2d3748; border-radius: 3px; }
</style>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────
# DATA LOADING & PROCESSING
# ─────────────────────────────────────────────
@st.cache_data
def load_data():
    df = pd.read_csv("HHS_Unaccompanied_Alien_Children_Program.csv")

    # Rename columns for convenience
    df.columns = ["Date", "CBP_Apprehended", "CBP_Custody", "CBP_Transferred", "HHS_Care", "HHS_Discharged"]

    # Drop fully empty rows
    df.dropna(how="all", inplace=True)

    # Parse dates
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    df.dropna(subset=["Date"], inplace=True)
    df.sort_values("Date", inplace=True)
    df.reset_index(drop=True, inplace=True)

    # Clean numeric columns (remove commas)
    for col in ["CBP_Apprehended", "CBP_Custody", "CBP_Transferred", "HHS_Care", "HHS_Discharged"]:
        df[col] = df[col].astype(str).str.replace(",", "").str.strip()
        df[col] = pd.to_numeric(df[col], errors="coerce")

    df.dropna(inplace=True)

    # ── Derived KPI Metrics ──
    # Transfer Efficiency Ratio: Transfers ÷ CBP Custody
    df["Transfer_Efficiency"] = np.where(
        df["CBP_Custody"] > 0, df["CBP_Transferred"] / df["CBP_Custody"], np.nan
    )

    # Discharge Effectiveness Index: Discharges ÷ HHS Care
    df["Discharge_Effectiveness"] = np.where(
        df["HHS_Care"] > 0, df["HHS_Discharged"] / df["HHS_Care"] * 100, np.nan
    )

    # Pipeline Throughput Rate: Total exits ÷ Total entries
    df["Pipeline_Throughput"] = np.where(
        df["CBP_Apprehended"] > 0,
        (df["CBP_Transferred"] + df["HHS_Discharged"]) / df["CBP_Apprehended"],
        np.nan,
    )

    # Backlog = HHS_Care (proxy for unresolved cases)
    df["Backlog"] = df["HHS_Care"]

    # Backlog Accumulation Rate: day-over-day change in HHS_Care
    df["Backlog_Rate"] = df["HHS_Care"].diff()

    # Outcome Stability Score: rolling 7-day std of Discharge Effectiveness
    df["Outcome_Stability"] = df["Discharge_Effectiveness"].rolling(7, min_periods=3).std()

    # Calendar features
    df["Year"] = df["Date"].dt.year
    df["Month"] = df["Date"].dt.month
    df["Month_Name"] = df["Date"].dt.strftime("%b %Y")
    df["DayOfWeek"] = df["Date"].dt.day_name()
    df["IsWeekend"] = df["Date"].dt.dayofweek >= 5
    df["Quarter"] = df["Date"].dt.to_period("Q").astype(str)

    return df


df_all = load_data()

# ─────────────────────────────────────────────
# COLOUR PALETTE (Plotly-friendly)
# ─────────────────────────────────────────────
COLORS = {
    "blue":   "#63b3ed",
    "green":  "#68d391",
    "orange": "#f6ad55",
    "red":    "#fc8181",
    "purple": "#b794f4",
    "teal":   "#4fd1c5",
    "yellow": "#f6e05e",
    "pink":   "#f687b3",
}
PLOTLY_TEMPLATE = dict(
    paper_bgcolor="rgba(13,21,40,0)",
    plot_bgcolor="rgba(13,21,40,0)",
    font=dict(color="#a0aec0", family="Inter"),
    xaxis=dict(gridcolor="rgba(99,179,237,0.08)", linecolor="rgba(99,179,237,0.15)"),
    yaxis=dict(gridcolor="rgba(99,179,237,0.08)", linecolor="rgba(99,179,237,0.15)"),
    legend=dict(bgcolor="rgba(26,54,93,0.5)", bordercolor="rgba(99,179,237,0.2)", borderwidth=1),
    colorway=[COLORS["blue"], COLORS["green"], COLORS["orange"], COLORS["red"], COLORS["purple"]],
)


def apply_template(fig, height=380):
    fig.update_layout(
        **PLOTLY_TEMPLATE,
        height=height,
        margin=dict(l=10, r=10, t=36, b=10),
        title_font=dict(size=13, color="#e2e8f0"),
    )
    return fig


def hex_to_rgba(hex_color: str, alpha: float = 0.12) -> str:
    """Convert a hex color string like '#63b3ed' to 'rgba(99,179,237,0.12)'."""
    h = hex_color.lstrip("#")
    r, g, b = int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)
    return f"rgba({r},{g},{b},{alpha})"


# ─────────────────────────────────────────────
# SIDEBAR – FILTERS
# ─────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style='text-align:center; padding:10px 0 20px'>
        <div style='font-size:1.9rem'>🏛️</div>
        <div style='font-size:0.95rem; font-weight:700; color:#63b3ed; line-height:1.3'>
            HHS · UAC Program
        </div>
        <div style='font-size:0.72rem; color:#718096; margin-top:2px'>Care Transition Analytics</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### 📅 Date Range")
    min_date = df_all["Date"].min().date()
    max_date = df_all["Date"].max().date()
    date_from = st.date_input("From", value=min_date, min_value=min_date, max_value=max_date)
    date_to   = st.date_input("To",   value=max_date, min_value=min_date, max_value=max_date)

    st.markdown("---")
    st.markdown("### 📊 Metric Toggles")
    show_transfer_eff  = st.toggle("Transfer Efficiency Ratio", value=True)
    show_discharge_eff = st.toggle("Discharge Effectiveness", value=True)
    show_throughput    = st.toggle("Pipeline Throughput", value=True)
    show_backlog       = st.toggle("Backlog Accumulation", value=True)
    show_stability     = st.toggle("Outcome Stability Score", value=True)

    st.markdown("---")
    st.markdown("### ⚠️ Alert Thresholds")
    transfer_threshold  = st.slider("Transfer Efficiency Alert (<)", 0.1, 1.0, 0.3, 0.05)
    discharge_threshold = st.slider("Discharge Effectiveness Alert (%) (<)", 1.0, 20.0, 5.0, 0.5)
    backlog_threshold   = st.slider("Backlog Alert (> children)", 3000, 12000, 6000, 500)

    st.markdown("---")
    st.markdown("### 📈 Rolling Window")
    rolling_window = st.slider("Days for rolling average", 3, 30, 7)

    st.markdown("---")
    st.markdown("""
    <div style='font-size:0.72rem; color:#4a5568; text-align:center; padding-top:4px'>
        Data: HHS UAC Program Dataset<br>
        Dashboard: Care Pipeline Analytics<br>
        © 2025 HHS Analytics Division
    </div>
    """, unsafe_allow_html=True)


# ─────────────────────────────────────────────
# FILTER DATA
# ─────────────────────────────────────────────
df = df_all[
    (df_all["Date"].dt.date >= date_from) &
    (df_all["Date"].dt.date <= date_to)
].copy()

if df.empty:
    st.error("No data available for the selected date range. Please adjust the filters.")
    st.stop()


# ─────────────────────────────────────────────
# HERO BANNER
# ─────────────────────────────────────────────
st.markdown("""
<div class="hero-banner">
    <div class="hero-badge">U.S. Department of Health & Human Services</div>
    <div class="hero-title">Care Transition Efficiency &amp; Placement Outcome Analytics</div>
    <div class="hero-subtitle">
        Unaccompanied Alien Children (UAC) Program · CBP → HHS → Sponsor Pipeline Intelligence
    </div>
</div>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────
# KPI SUMMARY CARDS
# ─────────────────────────────────────────────
def fmt(val, decimals=1, suffix="", prefix=""):
    if pd.isna(val): return "N/A"
    return f"{prefix}{val:,.{decimals}f}{suffix}"


avg_te  = df["Transfer_Efficiency"].mean()
avg_de  = df["Discharge_Effectiveness"].mean()
avg_pt  = df["Pipeline_Throughput"].mean()
avg_bl  = df["Backlog"].mean()
avg_stab = df["Outcome_Stability"].mean()

latest_te  = df["Transfer_Efficiency"].iloc[-1]  if len(df) > 0 else np.nan
prev_te    = df["Transfer_Efficiency"].iloc[-8]   if len(df) > 8 else np.nan
delta_te   = latest_te - prev_te if not pd.isna(prev_te) else np.nan

latest_de  = df["Discharge_Effectiveness"].iloc[-1]
prev_de    = df["Discharge_Effectiveness"].iloc[-8] if len(df) > 8 else np.nan
delta_de   = latest_de - prev_de if not pd.isna(prev_de) else np.nan

total_apprehended = int(df["CBP_Apprehended"].sum())
total_discharged  = int(df["HHS_Discharged"].sum())
total_transferred = int(df["CBP_Transferred"].sum())
peak_hhs  = int(df["HHS_Care"].max())
latest_bl = int(df["Backlog"].iloc[-1])


col1, col2, col3, col4, col5 = st.columns(5)

def kpi(col, card_class, value, label, delta=None, delta_dir="neutral", icon=""):
    direction_map = {"up": "▲", "down": "▼", "neutral": ""}
    delta_html = ""
    if delta is not None and not pd.isna(delta):
        d_cls = "up" if (delta_dir == "up") else ("down" if delta_dir == "down" else "neutral")
        arrow = "▲" if delta > 0 else "▼"
        delta_html = f'<div class="kpi-delta {d_cls}">{arrow} {abs(delta):.2f} vs prev week</div>'
    col.markdown(f"""
    <div class="kpi-card {card_class}">
        <div style="font-size:1.4rem; margin-bottom:4px">{icon}</div>
        <div class="kpi-value">{value}</div>
        <div class="kpi-label">{label}</div>
        {delta_html}
    </div>
    """, unsafe_allow_html=True)


kpi(col1, "blue",   fmt(avg_te, 3),           "Avg Transfer Efficiency",   delta_te,
    "up" if (not pd.isna(delta_te) and delta_te > 0) else "down", "🔄")
kpi(col2, "green",  fmt(avg_de, 2, "%"),       "Avg Discharge Effectiveness", delta_de,
    "up" if (not pd.isna(delta_de) and delta_de > 0) else "down", "✅")
kpi(col3, "orange", fmt(avg_pt, 2, "×"),       "Avg Pipeline Throughput",   icon="🚀")
kpi(col4, "red",    f"{latest_bl:,}",          "Current HHS Backlog",       icon="⚠️")
kpi(col5, "purple", fmt(avg_stab, 2),          "Outcome Stability σ",       icon="📊")

st.markdown("<br>", unsafe_allow_html=True)


# ─────────────────────────────────────────────
# ALERT PANEL
# ─────────────────────────────────────────────
alerts = []
latest_row = df.iloc[-1]

if latest_row["Transfer_Efficiency"] < transfer_threshold:
    alerts.append(("danger", "⚡", f"Transfer Efficiency CRITICAL: {latest_row['Transfer_Efficiency']:.3f} — below threshold of {transfer_threshold:.2f} on {latest_row['Date'].strftime('%b %d, %Y')}"))

if latest_row["Discharge_Effectiveness"] < discharge_threshold:
    alerts.append(("warning", "🔔", f"Discharge Effectiveness LOW: {latest_row['Discharge_Effectiveness']:.2f}% — below threshold of {discharge_threshold:.1f}% on {latest_row['Date'].strftime('%b %d, %Y')}"))

if latest_row["HHS_Care"] > backlog_threshold:
    alerts.append(("danger", "🚨", f"HHS Backlog EXCEEDS threshold: {int(latest_row['HHS_Care']):,} children in care (threshold: {backlog_threshold:,})"))

# Check for sustained backlog (5+ consecutive days HHS_Care increasing)
recent = df.tail(10)
if (recent["Backlog_Rate"] > 0).sum() >= 5:
    alerts.append(("warning", "📈", "Sustained backlog accumulation detected over recent 10-day period — rising HHS care load."))

if not alerts:
    alerts.append(("success", "✅", "All monitored metrics are within acceptable thresholds. System operating normally."))

with st.expander("🚨 Active Alerts & Threshold Notifications", expanded=True):
    for atype, icon, msg in alerts:
        st.markdown(f'<div class="alert-card {atype}"><span>{icon}</span><span>{msg}</span></div>', unsafe_allow_html=True)


# ─────────────────────────────────────────────
# TABS
# ─────────────────────────────────────────────
tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
    "🔄 Care Pipeline Flow",
    "📊 Efficiency Metrics",
    "🗂️ Backlog & Bottlenecks",
    "📅 Temporal Patterns",
    "📈 Outcome Trends",
    "📋 Data & Summary",
])


# ══════════════════════════════════════════════
# TAB 1 · CARE PIPELINE FLOW
# ══════════════════════════════════════════════
with tab1:
    st.markdown('<div class="section-header">Care Pipeline Flow Visualization</div>', unsafe_allow_html=True)

    # Rolling averages
    df_r = df.copy()
    df_r["CBP_Apprehended_RA"] = df_r["CBP_Apprehended"].rolling(rolling_window, min_periods=1).mean()
    df_r["CBP_Custody_RA"]     = df_r["CBP_Custody"].rolling(rolling_window, min_periods=1).mean()
    df_r["CBP_Transferred_RA"] = df_r["CBP_Transferred"].rolling(rolling_window, min_periods=1).mean()
    df_r["HHS_Care_RA"]        = df_r["HHS_Care"].rolling(rolling_window, min_periods=1).mean()
    df_r["HHS_Discharged_RA"]  = df_r["HHS_Discharged"].rolling(rolling_window, min_periods=1).mean()

    # Stacked area chart for pipeline volumes
    fig_flow = go.Figure()
    stages = [
        ("CBP_Apprehended_RA", "CBP Apprehended", COLORS["blue"]),
        ("CBP_Transferred_RA", "CBP → HHS Transfer", COLORS["teal"]),
        ("HHS_Discharged_RA",  "HHS → Sponsor Placement", COLORS["green"]),
    ]
    for col_name, label, color in stages:
        fig_flow.add_trace(go.Scatter(
            x=df_r["Date"], y=df_r[col_name],
            name=label, line=dict(color=color, width=2),
            fill="tozeroy", fillcolor=hex_to_rgba(color, 0.12),
            hovertemplate=f"<b>{label}</b><br>Date: %{{x|%b %d, %Y}}<br>Value: %{{y:.1f}}<extra></extra>",
        ))
    fig_flow.update_layout(title=f"Pipeline Flow Volumes ({rolling_window}-Day Rolling Avg)", **PLOTLY_TEMPLATE, height=380, margin=dict(l=10, r=10, t=40, b=10))
    st.plotly_chart(fig_flow, use_container_width=True)

    col_a, col_b = st.columns(2)

    with col_a:
        # HHS Care stock vs Discharges
        fig_stock = make_subplots(specs=[[{"secondary_y": True}]])
        fig_stock.add_trace(go.Scatter(
            x=df_r["Date"], y=df_r["HHS_Care_RA"],
            name="HHS Care (stock)", line=dict(color=COLORS["orange"], width=2),
            fill="tozeroy", fillcolor="rgba(246,173,85,0.08)",
        ), secondary_y=False)
        fig_stock.add_trace(go.Bar(
            x=df["Date"], y=df["HHS_Discharged"],
            name="Daily Discharges", marker_color=COLORS["green"],
            opacity=0.6,
        ), secondary_y=True)
        fig_stock.update_layout(title="HHS Care Load vs. Daily Discharges", **PLOTLY_TEMPLATE, height=340, margin=dict(l=10, r=10, t=40, b=10))
        fig_stock.update_yaxes(title_text="HHS Care Load", secondary_y=False, gridcolor="rgba(99,179,237,0.08)")
        fig_stock.update_yaxes(title_text="Daily Discharges", secondary_y=True, gridcolor="rgba(99,179,237,0.04)")
        st.plotly_chart(fig_stock, use_container_width=True)

    with col_b:
        # Sankey-style flow (latest 30-day totals)
        last30 = df.tail(30)
        total_in = int(last30["CBP_Apprehended"].sum())
        total_xfer = int(last30["CBP_Transferred"].sum())
        total_cbp_rem = max(0, total_in - total_xfer)
        total_disc = int(last30["HHS_Discharged"].sum())
        total_hhs_rem = max(0, int(last30["HHS_Care"].iloc[-1]) - total_disc)

        fig_sankey = go.Figure(go.Sankey(
            arrangement="snap",
            node=dict(
                pad=20, thickness=18,
                label=["CBP Apprehended", "CBP Retained", "HHS Transfer", "Sponsor Placement", "HHS Backlog"],
                color=[COLORS["blue"], COLORS["red"], COLORS["teal"], COLORS["green"], COLORS["orange"]],
            ),
            link=dict(
                source=[0, 0, 2, 2],
                target=[1, 2, 3, 4],
                value=[total_cbp_rem, total_xfer, total_disc, max(1, total_hhs_rem)],
                color=["rgba(252,129,129,0.3)", "rgba(99,179,237,0.3)", "rgba(104,211,145,0.3)", "rgba(246,173,85,0.3)"],
            ),
        ))
        fig_sankey.update_layout(title="Pipeline Flow (Last 30 Days)", **PLOTLY_TEMPLATE, height=340, margin=dict(l=10, r=10, t=40, b=10))
        st.plotly_chart(fig_sankey, use_container_width=True)

    # CBP custody waterfall
    st.markdown('<div class="section-header">CBP Custody Active Load Over Time</div>', unsafe_allow_html=True)
    fig_cbp = go.Figure()
    fig_cbp.add_trace(go.Scatter(
        x=df["Date"], y=df["CBP_Custody"],
        name="CBP Custody", line=dict(color=COLORS["blue"], width=1.5),
        fill="tozeroy", fillcolor="rgba(99,179,237,0.1)",
        hovertemplate="<b>CBP Custody</b><br>%{x|%b %d, %Y}: %{y:,}<extra></extra>",
    ))
    fig_cbp.add_trace(go.Scatter(
        x=df["Date"], y=df["CBP_Custody"].rolling(rolling_window, min_periods=1).mean(),
        name=f"{rolling_window}-Day Avg", line=dict(color=COLORS["yellow"], width=2, dash="dot"),
    ))
    fig_cbp.update_layout(title="Active CBP Custody Load", **PLOTLY_TEMPLATE, height=300, margin=dict(l=10, r=10, t=40, b=10))
    st.plotly_chart(fig_cbp, use_container_width=True)


# ══════════════════════════════════════════════
# TAB 2 · EFFICIENCY METRICS
# ══════════════════════════════════════════════
with tab2:
    st.markdown('<div class="section-header">Transfer & Discharge Efficiency Panels</div>', unsafe_allow_html=True)

    colA, colB = st.columns(2)

    with colA:
        if show_transfer_eff:
            fig_te = go.Figure()
            fig_te.add_trace(go.Scatter(
                x=df["Date"], y=df["Transfer_Efficiency"],
                name="Transfer Efficiency", mode="lines",
                line=dict(color=COLORS["blue"], width=1.5),
                fill="tozeroy", fillcolor="rgba(99,179,237,0.08)",
                hovertemplate="<b>Transfer Efficiency</b><br>%{x|%b %d, %Y}: %{y:.3f}<extra></extra>",
            ))
            fig_te.add_trace(go.Scatter(
                x=df["Date"],
                y=df["Transfer_Efficiency"].rolling(rolling_window, min_periods=1).mean(),
                name=f"{rolling_window}-Day Rolling Avg",
                line=dict(color=COLORS["yellow"], width=2, dash="dot"),
            ))
            fig_te.add_hline(y=transfer_threshold, line_dash="dash", line_color=COLORS["red"],
                             annotation_text=f"Alert Threshold ({transfer_threshold:.2f})",
                             annotation_font_color=COLORS["red"], annotation_position="top left")
            fig_te.update_layout(title="Transfer Efficiency Ratio (Transfers ÷ CBP Custody)", **PLOTLY_TEMPLATE, height=340, margin=dict(l=10, r=10, t=40, b=10))
            st.plotly_chart(fig_te, use_container_width=True)

    with colB:
        if show_discharge_eff:
            fig_de = go.Figure()
            fig_de.add_trace(go.Scatter(
                x=df["Date"], y=df["Discharge_Effectiveness"],
                name="Discharge Effectiveness (%)", mode="lines",
                line=dict(color=COLORS["green"], width=1.5),
                fill="tozeroy", fillcolor="rgba(104,211,145,0.08)",
                hovertemplate="<b>Discharge Effectiveness</b><br>%{x|%b %d, %Y}: %{y:.2f}%<extra></extra>",
            ))
            fig_de.add_trace(go.Scatter(
                x=df["Date"],
                y=df["Discharge_Effectiveness"].rolling(rolling_window, min_periods=1).mean(),
                name=f"{rolling_window}-Day Rolling Avg",
                line=dict(color=COLORS["yellow"], width=2, dash="dot"),
            ))
            fig_de.add_hline(y=discharge_threshold, line_dash="dash", line_color=COLORS["orange"],
                             annotation_text=f"Alert Threshold ({discharge_threshold:.1f}%)",
                             annotation_font_color=COLORS["orange"], annotation_position="top left")
            fig_de.update_layout(title="Discharge Effectiveness Index (Discharges ÷ HHS Care × 100)", **PLOTLY_TEMPLATE, height=340, margin=dict(l=10, r=10, t=40, b=10))
            st.plotly_chart(fig_de, use_container_width=True)

    colC, colD = st.columns(2)

    with colC:
        if show_throughput:
            fig_pt = go.Figure()
            fig_pt.add_trace(go.Scatter(
                x=df["Date"], y=df["Pipeline_Throughput"],
                name="Pipeline Throughput",
                line=dict(color=COLORS["purple"], width=1.5),
                fill="tozeroy", fillcolor="rgba(183,148,244,0.08)",
                hovertemplate="<b>Pipeline Throughput</b><br>%{x|%b %d, %Y}: %{y:.2f}×<extra></extra>",
            ))
            fig_pt.add_hline(y=1.0, line_dash="dash", line_color=COLORS["teal"],
                             annotation_text="Equilibrium (1.0×)", annotation_position="top left")
            fig_pt.update_layout(title="Pipeline Throughput Rate (Total Exits ÷ Total Entries)", **PLOTLY_TEMPLATE, height=300, margin=dict(l=10, r=10, t=40, b=10))
            st.plotly_chart(fig_pt, use_container_width=True)

    with colD:
        # Scatter: Transfer Efficiency vs Discharge Effectiveness
        fig_sc = px.scatter(
            df.dropna(subset=["Transfer_Efficiency", "Discharge_Effectiveness"]),
            x="Transfer_Efficiency", y="Discharge_Effectiveness",
            color="Year", size="HHS_Care",
            hover_data={"Date": "|%b %d, %Y", "HHS_Care": ":,"},
            labels={"Transfer_Efficiency": "Transfer Efficiency Ratio",
                    "Discharge_Effectiveness": "Discharge Effectiveness (%)"},
            color_discrete_sequence=[COLORS["blue"], COLORS["green"], COLORS["orange"], COLORS["purple"]],
            title="Transfer Efficiency vs Discharge Effectiveness",
        )
        fig_sc.update_layout(**PLOTLY_TEMPLATE, height=300, margin=dict(l=10, r=10, t=40, b=10))
        st.plotly_chart(fig_sc, use_container_width=True)

    # Monthly Avg Metrics Table
    st.markdown('<div class="section-header">Monthly KPI Summary</div>', unsafe_allow_html=True)
    monthly = df.groupby(["Year", "Month"]).agg(
        Month_Name=("Month_Name", "first"),
        Avg_Transfer_Efficiency=("Transfer_Efficiency", "mean"),
        Avg_Discharge_Effectiveness=("Discharge_Effectiveness", "mean"),
        Avg_Pipeline_Throughput=("Pipeline_Throughput", "mean"),
        Avg_Backlog=("HHS_Care", "mean"),
        Total_Discharged=("HHS_Discharged", "sum"),
        Total_Transferred=("CBP_Transferred", "sum"),
    ).reset_index(drop=True)

    monthly_display = monthly[["Month_Name", "Avg_Transfer_Efficiency",
                                "Avg_Discharge_Effectiveness", "Avg_Pipeline_Throughput",
                                "Avg_Backlog", "Total_Discharged", "Total_Transferred"]].copy()
    monthly_display.columns = ["Month", "Transfer Efficiency", "Discharge Eff. (%)",
                                "Throughput", "Avg Backlog", "Total Discharged", "Total Transferred"]
    monthly_display["Transfer Efficiency"] = monthly_display["Transfer Efficiency"].map("{:.3f}".format)
    monthly_display["Discharge Eff. (%)"]  = monthly_display["Discharge Eff. (%)"].map("{:.2f}%".format)
    monthly_display["Throughput"]          = monthly_display["Throughput"].map("{:.2f}×".format)
    monthly_display["Avg Backlog"]         = monthly_display["Avg Backlog"].map("{:,.0f}".format)
    monthly_display["Total Discharged"]    = monthly_display["Total Discharged"].map("{:,}".format)
    monthly_display["Total Transferred"]   = monthly_display["Total Transferred"].map("{:,}".format)

    st.dataframe(monthly_display.tail(12), use_container_width=True, hide_index=True)


# ══════════════════════════════════════════════
# TAB 3 · BACKLOG & BOTTLENECKS
# ══════════════════════════════════════════════
with tab3:
    st.markdown('<div class="section-header">Backlog Detection & Bottleneck Analysis</div>', unsafe_allow_html=True)

    col1, col2 = st.columns([3, 2])

    with col1:
        if show_backlog:
            # HHS Care backlog with alert threshold band
            fig_bl = go.Figure()
            fig_bl.add_hrect(
                y0=backlog_threshold, y1=df["HHS_Care"].max() * 1.05,
                fillcolor="rgba(252,129,129,0.07)", line_width=0,
                annotation_text="⚠️ Critical Zone", annotation_position="top left",
                annotation_font_color=COLORS["red"],
            )
            fig_bl.add_trace(go.Scatter(
                x=df["Date"], y=df["HHS_Care"],
                name="HHS Care (backlog)", fill="tozeroy",
                fillcolor="rgba(246,173,85,0.12)",
                line=dict(color=COLORS["orange"], width=2),
                hovertemplate="<b>HHS Care Backlog</b><br>%{x|%b %d, %Y}: %{y:,}<extra></extra>",
            ))
            fig_bl.add_hline(y=backlog_threshold, line_dash="dash", line_color=COLORS["red"],
                             annotation_text=f"Alert: {backlog_threshold:,}",
                             annotation_position="top right", annotation_font_color=COLORS["red"])
            fig_bl.update_layout(title="HHS Care Backlog Over Time", **PLOTLY_TEMPLATE, height=350, margin=dict(l=10, r=10, t=40, b=10))
            st.plotly_chart(fig_bl, use_container_width=True)

    with col2:
        # Backlog Accumulation Rate Distribution
        fig_brate = px.histogram(
            df.dropna(subset=["Backlog_Rate"]),
            x="Backlog_Rate", nbins=40,
            color_discrete_sequence=[COLORS["purple"]],
            title="Backlog Rate Distribution",
            labels={"Backlog_Rate": "Daily Change in HHS Care"},
        )
        fig_brate.add_vline(x=0, line_color=COLORS["teal"], line_dash="dash")
        fig_brate.update_layout(**PLOTLY_TEMPLATE, height=350, margin=dict(l=10, r=10, t=40, b=10))
        st.plotly_chart(fig_brate, use_container_width=True)

    # Inflow vs Outflow comparison
    st.markdown('<div class="section-header">Inflow vs. Successful Exit Comparison</div>', unsafe_allow_html=True)

    fig_cmp = make_subplots(rows=1, cols=1)
    fig_cmp.add_trace(go.Bar(
        x=df["Date"], y=df["CBP_Apprehended"],
        name="Daily Apprehensions (Inflow)",
        marker_color=COLORS["red"], opacity=0.7,
    ))
    fig_cmp.add_trace(go.Bar(
        x=df["Date"], y=df["HHS_Discharged"],
        name="Daily Discharges (Exit)",
        marker_color=COLORS["green"], opacity=0.7,
    ))
    fig_cmp.add_trace(go.Scatter(
        x=df["Date"],
        y=(df["CBP_Apprehended"] - df["HHS_Discharged"]).rolling(rolling_window, min_periods=1).mean(),
        name=f"Net Imbalance ({rolling_window}-Day Avg)",
        line=dict(color=COLORS["yellow"], width=2, dash="dot"),
    ))
    fig_cmp.update_layout(
        barmode="overlay",
        title="Daily Inflow (Apprehensions) vs. Successful Exits (Discharges)",
        **PLOTLY_TEMPLATE, height=360, margin=dict(l=10, r=10, t=40, b=10),
    )
    st.plotly_chart(fig_cmp, use_container_width=True)

    # Stagnation Detector – periods where HHS_Care grew for 5+ consecutive days
    st.markdown('<div class="section-header">Prolonged Stagnation Detection</div>', unsafe_allow_html=True)
    df["Stagnation"] = (df["Backlog_Rate"] > 0).astype(int)
    df["Stagnation_Block"] = (df["Stagnation"] != df["Stagnation"].shift()).cumsum()
    stag_groups = df[df["Stagnation"] == 1].groupby("Stagnation_Block").agg(
        Start=("Date", "min"), End=("Date", "max"), Days=("Date", "count"),
        Max_Backlog=("HHS_Care", "max"),
    ).reset_index(drop=True)
    stag_groups = stag_groups[stag_groups["Days"] >= 5].sort_values("Days", ascending=False)

    if not stag_groups.empty:
        fig_stag = go.Figure()
        fig_stag.add_trace(go.Scatter(
            x=df["Date"], y=df["HHS_Care"],
            name="HHS Care", line=dict(color=COLORS["orange"], width=1.5),
        ))
        for _, row in stag_groups.iterrows():
            fig_stag.add_vrect(
                x0=row["Start"], x1=row["End"],
                fillcolor="rgba(252,129,129,0.12)", line_width=0,
                annotation_text=f"{row['Days']}d",
                annotation_position="top left",
                annotation_font_color=COLORS["red"],
            )
        fig_stag.update_layout(title="Stagnation Periods (≥5 Consecutive Days of Rising HHS Care)", **PLOTLY_TEMPLATE, height=320, margin=dict(l=10, r=10, t=40, b=10))
        st.plotly_chart(fig_stag, use_container_width=True)

        st.markdown("**Top Stagnation Periods:**")
        stag_display = stag_groups.head(10).copy()
        stag_display["Start"] = stag_display["Start"].dt.strftime("%b %d, %Y")
        stag_display["End"]   = stag_display["End"].dt.strftime("%b %d, %Y")
        stag_display["Max_Backlog"] = stag_display["Max_Backlog"].map("{:,.0f}".format)
        st.dataframe(stag_display, use_container_width=True, hide_index=True)
    else:
        st.info("No sustained stagnation periods (≥5 days) found in the selected date range.")


# ══════════════════════════════════════════════
# TAB 4 · TEMPORAL PATTERNS
# ══════════════════════════════════════════════
with tab4:
    st.markdown('<div class="section-header">Temporal & Pattern Analysis</div>', unsafe_allow_html=True)

    # Weekday vs Weekend
    col1, col2 = st.columns(2)

    with col1:
        wd_avg = df.groupby("DayOfWeek")[["Transfer_Efficiency", "Discharge_Effectiveness",
                                           "CBP_Transferred", "HHS_Discharged"]].mean()
        day_order = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
        wd_avg = wd_avg.reindex([d for d in day_order if d in wd_avg.index])

        fig_wd = go.Figure()
        fig_wd.add_trace(go.Bar(
            x=wd_avg.index, y=wd_avg["Transfer_Efficiency"],
            name="Avg Transfer Efficiency", marker_color=COLORS["blue"], opacity=0.85,
        ))
        fig_wd.add_trace(go.Bar(
            x=wd_avg.index, y=wd_avg["Discharge_Effectiveness"] / 100,
            name="Avg Discharge Eff. (scaled)", marker_color=COLORS["green"], opacity=0.85,
        ))
        fig_wd.update_layout(barmode="group", title="Weekday vs Weekend Efficiency",
                              **PLOTLY_TEMPLATE, height=320, margin=dict(l=10, r=10, t=40, b=10))
        st.plotly_chart(fig_wd, use_container_width=True)

    with col2:
        # Weekday comparison: transfers & discharges
        we_compare = df.groupby("IsWeekend")[["CBP_Transferred", "HHS_Discharged"]].mean().reset_index()
        we_compare["Day_Type"] = we_compare["IsWeekend"].map({False: "Weekday", True: "Weekend"})
        fig_we = px.bar(
            we_compare.melt(id_vars="Day_Type", value_vars=["CBP_Transferred", "HHS_Discharged"]),
            x="Day_Type", y="value", color="variable", barmode="group",
            color_discrete_map={"CBP_Transferred": COLORS["blue"], "HHS_Discharged": COLORS["green"]},
            labels={"value": "Avg Daily Volume", "variable": "Metric"},
            title="Weekday vs Weekend: Avg Daily Volumes",
        )
        fig_we.update_layout(**PLOTLY_TEMPLATE, height=320, margin=dict(l=10, r=10, t=40, b=10))
        st.plotly_chart(fig_we, use_container_width=True)

    # Month-over-month
    st.markdown('<div class="section-header">Month-over-Month Placement Trends</div>', unsafe_allow_html=True)
    monthly_trend = df.groupby(["Year", "Month"]).agg(
        Month_Name=("Month_Name", "first"),
        Total_Discharged=("HHS_Discharged", "sum"),
        Total_Apprehended=("CBP_Apprehended", "sum"),
        Avg_HHS_Care=("HHS_Care", "mean"),
        Avg_TE=("Transfer_Efficiency", "mean"),
        Avg_DE=("Discharge_Effectiveness", "mean"),
    ).reset_index()

    fig_mom = go.Figure()
    fig_mom.add_trace(go.Bar(
        x=monthly_trend["Month_Name"], y=monthly_trend["Total_Discharged"],
        name="Monthly Discharges", marker_color=COLORS["green"], opacity=0.8,
    ))
    fig_mom.add_trace(go.Bar(
        x=monthly_trend["Month_Name"], y=monthly_trend["Total_Apprehended"],
        name="Monthly Apprehensions", marker_color=COLORS["red"], opacity=0.65,
    ))
    fig_mom.add_trace(go.Scatter(
        x=monthly_trend["Month_Name"], y=monthly_trend["Avg_HHS_Care"],
        name="Avg HHS Care Load", mode="lines+markers",
        line=dict(color=COLORS["orange"], width=2.5),
        yaxis="y2",
    ))
    fig_mom.update_layout(
        barmode="overlay",
        yaxis2=dict(overlaying="y", side="right", gridcolor="rgba(99,179,237,0.04)"),
        title="Monthly Apprehensions vs Discharges & Avg HHS Care Load",
        **PLOTLY_TEMPLATE, height=380, margin=dict(l=10, r=10, t=40, b=80),
    )
    fig_mom.update_xaxes(tickangle=-45)
    st.plotly_chart(fig_mom, use_container_width=True)


    # Heatmap: Month × DayOfWeek for discharges
    st.markdown('<div class="section-header">Seasonal Heatmap: Daily Discharge Intensity</div>', unsafe_allow_html=True)
    df["Week_Num"] = df["Date"].dt.isocalendar().week
    df["Year_Week"] = df["Date"].dt.strftime("%Y-W%U")
    heat_df = df.pivot_table(
        index="DayOfWeek", columns="Month_Name", values="HHS_Discharged", aggfunc="mean"
    )
    heat_df = heat_df.reindex([d for d in day_order if d in heat_df.index])

    fig_heat = px.imshow(
        heat_df,
        color_continuous_scale=[[0, "#0d1528"], [0.5, "#2d4a7a"], [1, "#63b3ed"]],
        title="Avg Daily HHS Discharges by Day-of-Week × Month",
        labels={"color": "Avg Discharges"},
        aspect="auto",
    )
    fig_heat.update_layout(**PLOTLY_TEMPLATE, height=340, margin=dict(l=10, r=10, t=40, b=10))
    st.plotly_chart(fig_heat, use_container_width=True)


# ══════════════════════════════════════════════
# TAB 5 · OUTCOME TRENDS
# ══════════════════════════════════════════════
with tab5:
    st.markdown('<div class="section-header">Outcome Stability & Trend Analysis</div>', unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        if show_stability:
            fig_stab = go.Figure()
            fig_stab.add_trace(go.Scatter(
                x=df["Date"], y=df["Outcome_Stability"],
                name="Outcome Stability σ",
                fill="tozeroy", fillcolor="rgba(183,148,244,0.1)",
                line=dict(color=COLORS["purple"], width=2),
                hovertemplate="<b>Outcome Stability σ</b><br>%{x|%b %d, %Y}: %{y:.2f}<extra></extra>",
            ))
            fig_stab.update_layout(title="Outcome Stability Score (Rolling σ of Discharge Effectiveness)", **PLOTLY_TEMPLATE, height=320, margin=dict(l=10, r=10, t=40, b=10))
            st.plotly_chart(fig_stab, use_container_width=True)

    with col2:
        # Variability: boxplot of Discharge_Effectiveness by Year
        fig_box = px.box(
            df.dropna(subset=["Discharge_Effectiveness"]),
            x="Year", y="Discharge_Effectiveness",
            color="Year",
            color_discrete_sequence=[COLORS["blue"], COLORS["green"], COLORS["orange"], COLORS["purple"]],
            title="Discharge Effectiveness Distribution by Year",
            labels={"Discharge_Effectiveness": "Discharge Effectiveness (%)"},
        )
        fig_box.update_layout(**PLOTLY_TEMPLATE, height=320, margin=dict(l=10, r=10, t=40, b=10), showlegend=False)
        st.plotly_chart(fig_box, use_container_width=True)

    # Sudden drops detector
    st.markdown('<div class="section-header">Sudden Drop Detection in Reunification Success</div>', unsafe_allow_html=True)
    df["DE_Zscore"] = (df["Discharge_Effectiveness"] - df["Discharge_Effectiveness"].rolling(30, min_periods=5).mean()) / \
                       (df["Discharge_Effectiveness"].rolling(30, min_periods=5).std() + 0.001)
    drops = df[df["DE_Zscore"] < -2.0].copy()

    fig_drops = go.Figure()
    fig_drops.add_trace(go.Scatter(
        x=df["Date"], y=df["Discharge_Effectiveness"],
        name="Discharge Effectiveness", line=dict(color=COLORS["green"], width=1.5),
        fill="tozeroy", fillcolor="rgba(104,211,145,0.06)",
    ))
    if not drops.empty:
        fig_drops.add_trace(go.Scatter(
            x=drops["Date"], y=drops["Discharge_Effectiveness"],
            mode="markers", name="Sudden Drop (Z < -2)",
            marker=dict(color=COLORS["red"], size=8, symbol="triangle-down"),
        ))
    fig_drops.update_layout(title="Discharge Effectiveness with Anomaly Markers (Z-score < −2σ)", **PLOTLY_TEMPLATE, height=340, margin=dict(l=10, r=10, t=40, b=10))
    st.plotly_chart(fig_drops, use_container_width=True)

    # Quarterly trend
    st.markdown('<div class="section-header">Quarterly Performance Trends</div>', unsafe_allow_html=True)
    quarterly = df.groupby("Quarter").agg(
        Avg_TE=("Transfer_Efficiency", "mean"),
        Avg_DE=("Discharge_Effectiveness", "mean"),
        Avg_PT=("Pipeline_Throughput", "mean"),
        Total_Discharged=("HHS_Discharged", "sum"),
        Total_Apprehended=("CBP_Apprehended", "sum"),
    ).reset_index()

    fig_q = make_subplots(rows=1, cols=3, subplot_titles=[
        "Avg Transfer Efficiency", "Avg Discharge Effectiveness (%)", "Avg Pipeline Throughput"
    ])
    for i, (col_name, color) in enumerate([("Avg_TE", COLORS["blue"]), ("Avg_DE", COLORS["green"]), ("Avg_PT", COLORS["purple"])], 1):
        fig_q.add_trace(go.Bar(
            x=quarterly["Quarter"], y=quarterly[col_name],
            marker_color=color, opacity=0.85, showlegend=False,
        ), row=1, col=i)
    fig_q.update_layout(**PLOTLY_TEMPLATE, height=340, margin=dict(l=10, r=10, t=60, b=10), title="Quarterly KPI Benchmarks")
    fig_q.update_xaxes(tickangle=-45, gridcolor="rgba(99,179,237,0.08)", linecolor="rgba(99,179,237,0.15)")

    st.plotly_chart(fig_q, use_container_width=True)


# ══════════════════════════════════════════════
# TAB 6 · DATA & SUMMARY
# ══════════════════════════════════════════════
with tab6:
    st.markdown('<div class="section-header">Executive Summary</div>', unsafe_allow_html=True)

    total_days     = (df["Date"].max() - df["Date"].min()).days
    avg_daily_in   = df["CBP_Apprehended"].mean()
    avg_daily_out  = df["HHS_Discharged"].mean()
    peak_hhs_date  = df.loc[df["HHS_Care"].idxmax(), "Date"].strftime("%b %d, %Y")
    pct_days_above = (df["HHS_Care"] > backlog_threshold).mean() * 100

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Reporting Period", f"{total_days} days")
    c2.metric("Total Apprehensions", f"{total_apprehended:,}")
    c3.metric("Total Discharges", f"{total_discharged:,}")
    c4.metric("Total CBP→HHS Transfers", f"{total_transferred:,}")

    c5, c6, c7, c8 = st.columns(4)
    c5.metric("Peak HHS Care", f"{peak_hhs:,}", f"on {peak_hhs_date}")
    c6.metric("Avg Daily Apprehensions", f"{avg_daily_in:.1f}")
    c7.metric("Avg Daily Discharges", f"{avg_daily_out:.1f}")
    c8.metric("% Days Above Backlog Alert", f"{pct_days_above:.1f}%")

    st.markdown("---")
    st.markdown("""
    <div class="section-header">Key Findings & Recommendations</div>

    <div style='background:rgba(26,54,93,0.4); border:1px solid rgba(99,179,237,0.2); border-radius:12px; padding:20px; margin-bottom:16px;'>
        <b style='color:#63b3ed'>📌 Pipeline Efficiency:</b>
        <p style='color:#cbd5e0; margin:8px 0 0;'>
        The transfer efficiency ratio and discharge effectiveness index provide quantifiable process signals.
        Sustained low transfer efficiency indicates bottlenecks in the CBP → HHS handoff, while poor discharge
        effectiveness points to case management capacity constraints.
        </p>
    </div>

    <div style='background:rgba(26,54,93,0.4); border:1px solid rgba(99,179,237,0.2); border-radius:12px; padding:20px; margin-bottom:16px;'>
        <b style='color:#68d391'>📌 Backlog Management:</b>
        <p style='color:#cbd5e0; margin:8px 0 0;'>
        Periods where HHS care exceeds the alert threshold signal systemic backlog. Proactive monitoring
        of the Backlog Accumulation Rate allows early intervention before cascading delays occur.
        </p>
    </div>

    <div style='background:rgba(26,54,93,0.4); border:1px solid rgba(99,179,237,0.2); border-radius:12px; padding:20px; margin-bottom:16px;'>
        <b style='color:#f6ad55'>📌 Temporal Patterns:</b>
        <p style='color:#cbd5e0; margin:8px 0 0;'>
        Weekday vs. weekend analysis reveals operational gaps. Weekend processing typically shows reduced
        discharge volumes. Seasonal peaks (spring/summer) require surge capacity planning.
        </p>
    </div>

    <div style='background:rgba(26,54,93,0.4); border:1px solid rgba(99,179,237,0.2); border-radius:12px; padding:20px;'>
        <b style='color:#b794f4'>📌 Outcome Stability:</b>
        <p style='color:#cbd5e0; margin:8px 0 0;'>
        High variance in discharge effectiveness (large σ) indicates inconsistent placement outcomes.
        Anomalous drops identified via Z-score analysis pinpoint dates requiring investigative review
        for case management process failures.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown('<div class="section-header">Raw Dataset Explorer</div>', unsafe_allow_html=True)

    # Show derived dataset
    display_cols = {
        "Date": "Date",
        "CBP_Apprehended": "CBP Apprehended",
        "CBP_Custody": "CBP Custody",
        "CBP_Transferred": "CBP Transferred",
        "HHS_Care": "HHS Care",
        "HHS_Discharged": "HHS Discharged",
        "Transfer_Efficiency": "Transfer Efficiency",
        "Discharge_Effectiveness": "Discharge Eff. (%)",
        "Pipeline_Throughput": "Pipeline Throughput",
        "Backlog_Rate": "Backlog Rate",
    }
    df_show = df[list(display_cols.keys())].copy()
    df_show.rename(columns=display_cols, inplace=True)
    df_show["Date"] = df_show["Date"].dt.strftime("%b %d, %Y")
    df_show["Transfer Efficiency"] = df_show["Transfer Efficiency"].map(lambda x: f"{x:.3f}" if pd.notna(x) else "N/A")
    df_show["Discharge Eff. (%)"]  = df_show["Discharge Eff. (%)"].map(lambda x: f"{x:.2f}%" if pd.notna(x) else "N/A")
    df_show["Pipeline Throughput"] = df_show["Pipeline Throughput"].map(lambda x: f"{x:.2f}×" if pd.notna(x) else "N/A")
    df_show["Backlog Rate"] = df_show["Backlog Rate"].map(lambda x: f"{x:+.0f}" if pd.notna(x) else "N/A")

    st.dataframe(df_show.sort_values("Date", ascending=False), use_container_width=True, hide_index=True, height=400)

    # Download
    csv_data = df[[
        "Date", "CBP_Apprehended", "CBP_Custody", "CBP_Transferred", "HHS_Care", "HHS_Discharged",
        "Transfer_Efficiency", "Discharge_Effectiveness", "Pipeline_Throughput",
        "Backlog_Rate", "Outcome_Stability",
    ]].copy()
    csv_data["Date"] = csv_data["Date"].dt.strftime("%Y-%m-%d")
    st.download_button(
        "⬇️ Download Analytics Dataset (CSV)",
        data=csv_data.to_csv(index=False),
        file_name="UAC_Care_Transition_Analytics.csv",
        mime="text/csv",
    )

# ─────────────────────────────────────────────
# FOOTER
# ─────────────────────────────────────────────
st.markdown("---")
st.markdown("""
<div style='text-align:center; color:#4a5568; font-size:0.78rem; padding:8px 0 16px;'>
    U.S. Department of Health & Human Services · Unaccompanied Alien Children Program<br>
    Care Transition Efficiency & Placement Outcome Analytics Dashboard · Built with Streamlit & Plotly
</div>
""", unsafe_allow_html=True)
