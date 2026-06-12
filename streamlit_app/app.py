"""
Global Tourism Trends Dashboard
================================
Run with:  streamlit run tourism_dashboard.py
Requires:  pip install streamlit pandas plotly
Place 'global_tourism_150k.csv' in the same folder as this script.
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# ── Page config ────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Global Tourism Dashboard",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Custom CSS ─────────────────────────────────────────────────────────────────
st.markdown("""
<style>
    .main { background-color: #f0f4f8; }
    .block-container { padding-top: 1.5rem; padding-bottom: 1rem; }
    .kpi-card {
        background: white;
        border-radius: 12px;
        padding: 20px 16px;
        text-align: center;
        box-shadow: 0 2px 8px rgba(0,0,0,0.08);
        border-left: 5px solid;
    }
    .kpi-title { font-size: 13px; color: #6b7280; font-weight: 600; margin-bottom: 6px; }
    .kpi-value { font-size: 28px; font-weight: 800; margin: 0; }
    .section-header {
        background: linear-gradient(90deg, #1B3A6B, #2E6DA4);
        color: white;
        padding: 10px 18px;
        border-radius: 8px;
        font-size: 16px;
        font-weight: 700;
        margin: 18px 0 10px 0;
    }
    div[data-testid="stMetricValue"] { font-size: 1.8rem; }
</style>
""", unsafe_allow_html=True)

# ── Load data ──────────────────────────────────────────────────────────────────
@st.cache_data
def load_data():
    df = pd.read_csv("../data/global_tourism_150k.csv")
    return df

df = load_data()

# ── Sidebar filters ────────────────────────────────────────────────────────────
st.sidebar.image("https://cdn-icons-png.flaticon.com/512/201/201623.png", width=60)
st.sidebar.title("🌍 Tourism Dashboard")
st.sidebar.markdown("---")

years       = sorted(df["Year"].unique())
regions     = sorted(df["Region"].unique())
countries   = sorted(df["Country"].unique())

selected_years = st.sidebar.slider(
    "📅 Year Range",
    min_value=int(min(years)),
    max_value=int(max(years)),
    value=(int(min(years)), int(max(years)))
)

selected_regions = st.sidebar.multiselect(
    "🌐 Regions",
    options=regions,
    default=regions
)

selected_countries = st.sidebar.multiselect(
    "🏳️ Countries",
    options=countries,
    default=countries
)

st.sidebar.markdown("---")
st.sidebar.caption(f"📊 Dataset: 150,000 records · 20 countries · 7 regions · 26 years")

# ── Apply filters ──────────────────────────────────────────────────────────────
mask = (
    df["Year"].between(*selected_years) &
    df["Region"].isin(selected_regions) &
    df["Country"].isin(selected_countries)
)
fdf = df[mask]

# ── Aggregations ───────────────────────────────────────────────────────────────
by_year    = fdf.groupby("Year").agg(
    Tourist_Arrivals=("Tourist_Arrivals","sum"),
    Revenue=("Revenue_USD_Billion","sum"),
    Expenditure=("Expenditure_USD_Billion","sum"),
    Domestic=("Domestic_Tourists_Million","sum"),
    Employment=("Employment_Million","sum"),
    GDP_Pct=("GDP_Contribution_Percent","mean")
).reset_index()

by_region  = fdf.groupby("Region").agg(
    Tourist_Arrivals=("Tourist_Arrivals","sum"),
    Revenue=("Revenue_USD_Billion","sum"),
    Employment=("Employment_Million","sum"),
    GDP_Pct=("GDP_Contribution_Percent","mean")
).reset_index().sort_values("Revenue", ascending=False)

by_country = fdf.groupby("Country").agg(
    Tourist_Arrivals=("Tourist_Arrivals","sum"),
    Revenue=("Revenue_USD_Billion","sum"),
    Expenditure=("Expenditure_USD_Billion","sum"),
    Employment=("Employment_Million","sum"),
    GDP_Pct=("GDP_Contribution_Percent","mean")
).reset_index().sort_values("Revenue", ascending=False)

# ── Header ─────────────────────────────────────────────────────────────────────
st.markdown("""
<div style='background:linear-gradient(135deg,#1B3A6B,#0E7C7B);
     padding:22px 28px;border-radius:14px;margin-bottom:20px;'>
  <h1 style='color:white;margin:0;font-size:28px;'>🌍 Global Tourism Trends Dashboard</h1>
  <p style='color:#a8d8ea;margin:4px 0 0 0;font-size:14px;'>
    Comprehensive analysis · 2000–2025 · 20 Countries · 7 Regions
  </p>
</div>
""", unsafe_allow_html=True)

# ── KPI Row ────────────────────────────────────────────────────────────────────
k1, k2, k3, k4, k5 = st.columns(5)

total_arrivals = int(fdf["Tourist_Arrivals"].sum())
total_revenue  = fdf["Revenue_USD_Billion"].sum()
avg_gdp        = fdf["GDP_Contribution_Percent"].mean()
total_emp      = fdf["Employment_Million"].sum()
top_country    = by_country.iloc[0]["Country"] if not by_country.empty else "N/A"

kpi_data = [
    (k1, "✈️ Tourist Arrivals", f"{total_arrivals:,}", "#1B3A6B"),
    (k2, "💰 Revenue (USD B)", f"${total_revenue:,.1f}", "#0E7C7B"),
    (k3, "📈 Avg GDP Contrib", f"{avg_gdp:.2f}%", "#E07B00"),
    (k4, "👷 Employment (M)", f"{total_emp:,.1f}", "#2D6A4F"),
    (k5, "🏆 Top Country", top_country, "#7B1D1D"),
]

for col, title, value, color in kpi_data:
    with col:
        st.markdown(f"""
        <div class="kpi-card" style="border-left-color:{color};">
            <div class="kpi-title">{title}</div>
            <div class="kpi-value" style="color:{color};">{value}</div>
        </div>
        """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# ROW 1: Arrivals Trend + Revenue vs Expenditure
# ══════════════════════════════════════════════════════════════════════════════
st.markdown('<div class="section-header">📊 Trend Analysis</div>', unsafe_allow_html=True)
col1, col2 = st.columns(2)

with col1:
    fig = px.area(
        by_year, x="Year", y="Tourist_Arrivals",
        title="Tourist Arrivals Over Time",
        labels={"Tourist_Arrivals": "Arrivals", "Year": "Year"},
        color_discrete_sequence=["#1B3A6B"],
    )
    fig.update_traces(fill="tozeroy", line_color="#1B3A6B", fillcolor="rgba(27,58,107,0.15)")
    fig.update_layout(
        plot_bgcolor="white", paper_bgcolor="white",
        margin=dict(t=40, b=30, l=10, r=10),
        title_font_size=14,
        xaxis=dict(showgrid=False),
        yaxis=dict(gridcolor="#f0f0f0"),
    )
    st.plotly_chart(fig, use_container_width=True)

with col2:
    fig2 = make_subplots(specs=[[{"secondary_y": False}]])
    fig2.add_trace(go.Bar(
        x=by_year["Year"], y=by_year["Revenue"],
        name="Revenue", marker_color="#0E7C7B", opacity=0.85
    ))
    fig2.add_trace(go.Bar(
        x=by_year["Year"], y=by_year["Expenditure"],
        name="Expenditure", marker_color="#E07B00", opacity=0.85
    ))
    fig2.update_layout(
        title="Revenue vs Expenditure (USD B)",
        barmode="group",
        plot_bgcolor="white", paper_bgcolor="white",
        margin=dict(t=40, b=30, l=10, r=10),
        title_font_size=14,
        legend=dict(orientation="h", y=-0.15),
        xaxis=dict(showgrid=False),
        yaxis=dict(gridcolor="#f0f0f0"),
    )
    st.plotly_chart(fig2, use_container_width=True)

# ══════════════════════════════════════════════════════════════════════════════
# ROW 2: Region Breakdown + GDP Contribution
# ══════════════════════════════════════════════════════════════════════════════
st.markdown('<div class="section-header">🌐 Regional & Economic Insights</div>', unsafe_allow_html=True)
col3, col4 = st.columns(2)

with col3:
    palette = ["#1B3A6B","#0E7C7B","#E07B00","#2D6A4F","#7B1D1D","#5C4033","#37474F"]
    fig3 = px.bar(
        by_region.sort_values("Revenue"),
        x="Revenue", y="Region", orientation="h",
        title="Total Revenue by Region (USD B)",
        color="Region",
        color_discrete_sequence=palette,
        labels={"Revenue": "Revenue (USD B)"},
    )
    fig3.update_layout(
        showlegend=False,
        plot_bgcolor="white", paper_bgcolor="white",
        margin=dict(t=40, b=30, l=10, r=10),
        title_font_size=14,
        xaxis=dict(gridcolor="#f0f0f0"),
        yaxis=dict(showgrid=False),
    )
    st.plotly_chart(fig3, use_container_width=True)

with col4:
    fig4 = px.line(
        by_year, x="Year", y="GDP_Pct",
        title="Average GDP Contribution (%) Over Time",
        labels={"GDP_Pct": "GDP Contribution (%)", "Year": "Year"},
        color_discrete_sequence=["#E07B00"],
        markers=True,
    )
    fig4.update_traces(line_width=2.5, marker_size=6)
    fig4.update_layout(
        plot_bgcolor="white", paper_bgcolor="white",
        margin=dict(t=40, b=30, l=10, r=10),
        title_font_size=14,
        xaxis=dict(showgrid=False),
        yaxis=dict(gridcolor="#f0f0f0"),
    )
    st.plotly_chart(fig4, use_container_width=True)

# ══════════════════════════════════════════════════════════════════════════════
# ROW 3: Country Rankings + Scatter
# ══════════════════════════════════════════════════════════════════════════════
st.markdown('<div class="section-header">🏳️ Country Performance</div>', unsafe_allow_html=True)
col5, col6 = st.columns(2)

with col5:
    top10 = by_country.head(10).sort_values("Revenue")
    fig5 = px.bar(
        top10, x="Revenue", y="Country", orientation="h",
        title="Top 10 Countries by Revenue (USD B)",
        color="Revenue",
        color_continuous_scale=["#a8d8ea","#1B3A6B"],
        labels={"Revenue": "Revenue (USD B)"},
    )
    fig5.update_layout(
        coloraxis_showscale=False,
        plot_bgcolor="white", paper_bgcolor="white",
        margin=dict(t=40, b=30, l=10, r=10),
        title_font_size=14,
        xaxis=dict(gridcolor="#f0f0f0"),
        yaxis=dict(showgrid=False),
    )
    st.plotly_chart(fig5, use_container_width=True)

with col6:
    scatter_df = fdf.groupby(["Country","Region"]).agg(
        Revenue=("Revenue_USD_Billion","sum"),
        Arrivals=("Tourist_Arrivals","sum"),
        GDP=("GDP_Contribution_Percent","mean"),
        Employment=("Employment_Million","sum"),
    ).reset_index()

    fig6 = px.scatter(
        scatter_df,
        x="Arrivals", y="Revenue",
        size="Employment", color="Region",
        hover_name="Country",
        title="Revenue vs Arrivals (bubble = Employment)",
        labels={"Arrivals": "Total Arrivals", "Revenue": "Revenue (USD B)"},
        color_discrete_sequence=px.colors.qualitative.Bold,
    )
    fig6.update_layout(
        plot_bgcolor="white", paper_bgcolor="white",
        margin=dict(t=40, b=30, l=10, r=10),
        title_font_size=14,
        xaxis=dict(gridcolor="#f0f0f0"),
        yaxis=dict(gridcolor="#f0f0f0"),
        legend=dict(orientation="h", y=-0.25, font_size=10),
    )
    st.plotly_chart(fig6, use_container_width=True)

# ══════════════════════════════════════════════════════════════════════════════
# ROW 4: Employment Trend + Region Pie
# ══════════════════════════════════════════════════════════════════════════════
st.markdown('<div class="section-header">👷 Employment & Share Analysis</div>', unsafe_allow_html=True)
col7, col8 = st.columns(2)

with col7:
    fig7 = px.bar(
        by_year, x="Year", y="Employment",
        title="Total Employment in Tourism (Millions)",
        labels={"Employment": "Employment (M)"},
        color="Employment",
        color_continuous_scale=["#c8e6c9","#2D6A4F"],
    )
    fig7.update_layout(
        coloraxis_showscale=False,
        plot_bgcolor="white", paper_bgcolor="white",
        margin=dict(t=40, b=30, l=10, r=10),
        title_font_size=14,
        xaxis=dict(showgrid=False),
        yaxis=dict(gridcolor="#f0f0f0"),
    )
    st.plotly_chart(fig7, use_container_width=True)

with col8:
    fig8 = px.pie(
        by_region, values="Tourist_Arrivals", names="Region",
        title="Tourist Arrivals Share by Region",
        hole=0.4,
        color_discrete_sequence=["#1B3A6B","#0E7C7B","#E07B00","#2D6A4F",
                                  "#7B1D1D","#5C4033","#37474F"],
    )
    fig8.update_traces(textposition="outside", textinfo="percent+label")
    fig8.update_layout(
        plot_bgcolor="white", paper_bgcolor="white",
        margin=dict(t=40, b=30, l=10, r=10),
        title_font_size=14,
        showlegend=False,
    )
    st.plotly_chart(fig8, use_container_width=True)

# ══════════════════════════════════════════════════════════════════════════════
# DATA TABLE
# ══════════════════════════════════════════════════════════════════════════════
st.markdown('<div class="section-header">📋 Country Summary Table</div>', unsafe_allow_html=True)

display_df = by_country.copy()
display_df.columns = ["Country","Total Arrivals","Revenue (USD B)",
                       "Expenditure (USD B)","Employment (M)","Avg GDP %"]
display_df["Revenue (USD B)"]      = display_df["Revenue (USD B)"].round(2)
display_df["Expenditure (USD B)"]  = display_df["Expenditure (USD B)"].round(2)
display_df["Employment (M)"]       = display_df["Employment (M)"].round(2)
display_df["Avg GDP %"]            = display_df["Avg GDP %"].round(2)
display_df["Total Arrivals"]       = display_df["Total Arrivals"].apply(lambda x: f"{x:,}")

st.dataframe(
    display_df,
    use_container_width=True,
    hide_index=True,
    height=400,
)

# ── Footer ─────────────────────────────────────────────────────────────────────
st.markdown("""
<div style='text-align:center;color:#9ca3af;font-size:12px;margin-top:30px;
     padding:12px;border-top:1px solid #e5e7eb;'>
    🌍 Global Tourism Trends Dashboard &nbsp;|&nbsp; 150,000 records · 20 countries · 7 regions · 2000–2025
</div>
""", unsafe_allow_html=True)
