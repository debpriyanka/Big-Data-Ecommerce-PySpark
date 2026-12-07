import ast
from pathlib import Path

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

# ============================================================
# PAGE CONFIGURATION
# ============================================================
st.set_page_config(
    page_title="E-Commerce Intelligence | PySpark",
    page_icon="🛍️",
    layout="wide",
    initial_sidebar_state="expanded",
)

DATA_DIR = Path(__file__).parent

# ============================================================
# COLORFUL UI THEME
# ============================================================
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'DM Sans', sans-serif;
    }
    .stApp {
        background: linear-gradient(135deg, #f6f7ff 0%, #f4f8ff 48%, #f8f5ff 100%);
    }
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #111936 0%, #25245a 58%, #39256d 100%);
    }
    [data-testid="stSidebar"] * {
        color: #f4f5ff !important;
    }
    .hero {
        padding: 28px 32px;
        border-radius: 22px;
        color: white;
        background: linear-gradient(110deg, #20245f 0%, #5141a8 52%, #8b5cf6 100%);
        box-shadow: 0 12px 32px rgba(49, 46, 129, .18);
        margin-bottom: 22px;
    }
    .hero h1 { color: white; font-size: 2.15rem; margin: 0 0 7px 0; }
    .hero p { color: #e6e7ff; margin: 0; font-size: 1rem; }
    .kpi {
        padding: 19px 20px;
        border-radius: 18px;
        color: white;
        min-height: 116px;
        box-shadow: 0 8px 22px rgba(31, 41, 90, .12);
    }
    .kpi .label { font-size: .88rem; opacity: .9; font-weight: 600; }
    .kpi .value { font-size: 1.75rem; font-weight: 800; margin-top: 8px; }
    .kpi .hint { font-size: .76rem; opacity: .82; margin-top: 3px; }
    .kpi1 { background: linear-gradient(135deg,#2563eb,#4f46e5); }
    .kpi2 { background: linear-gradient(135deg,#0891b2,#06b6d4); }
    .kpi3 { background: linear-gradient(135deg,#7c3aed,#a855f7); }
    .kpi4 { background: linear-gradient(135deg,#db2777,#f472b6); }
    .kpi5 { background: linear-gradient(135deg,#059669,#34d399); }
    .kpi6 { background: linear-gradient(135deg,#d97706,#fbbf24); }
    .section-title {
        color: #25245a;
        font-size: 1.35rem;
        font-weight: 800;
        margin: 12px 0 12px 0;
    }
    .insight {
        background: white;
        border-left: 5px solid #7c3aed;
        border-radius: 12px;
        padding: 15px 18px;
        color: #30345c;
        box-shadow: 0 4px 16px rgba(31,41,90,.06);
        margin: 8px 0 16px 0;
    }
    div[data-testid="stDataFrame"] {
        border: 1px solid #e4e7f2;
        border-radius: 12px;
        overflow: hidden;
    }
    h1, h2, h3 { color: #24265b; }
    </style>
    """,
    unsafe_allow_html=True,
)

# ============================================================
# DATA LOADING
# ============================================================
FILES = {
    "summary": "business_summary.csv",
    "monthly": "monthly_sales.csv",
    "hourly": "hourly_sales.csv",
    "country": "country_sales.csv",
    "products": "top_products.csv",
    "customers": "customer_segments.csv",
    "clusters": "cluster_summary.csv",
    "itemsets": "frequent_itemsets.csv",
    "rules": "association_rules.csv",
    "recommendations": "recommendations.csv",
}

@st.cache_data
def load_csv(filename):
    path = DATA_DIR / filename
    if not path.exists():
        raise FileNotFoundError(f"Missing file: {filename}")
    return pd.read_csv(path)

try:
    data = {key: load_csv(filename) for key, filename in FILES.items()}
except Exception as exc:
    st.error(f"Could not load dashboard data: {exc}")
    st.info("Keep app.py and all ten CSV files together in the same folder.")
    st.stop()

summary = data["summary"].iloc[0]
monthly = data["monthly"].copy()
hourly = data["hourly"].copy()
country = data["country"].copy()
products = data["products"].copy()
customers = data["customers"].copy()
clusters = data["clusters"].copy()
itemsets = data["itemsets"].copy()
rules = data["rules"].copy()
recommendations = data["recommendations"].copy()

# Numeric conversions protect charts from CSV type inconsistencies.
for frame, cols in [
    (monthly, ["Monthly_Revenue", "Monthly_Quantity"]),
    (hourly, ["Hour", "Total_Invoices", "Total_Units", "Hourly_Revenue"]),
    (country, ["Total_Revenue", "Total_Quantity", "Total_Invoices"]),
    (products, ["Total_Units_Sold", "Total_Revenue"]),
    (customers, ["Recency", "Frequency", "Monetary", "Cluster"]),
    (clusters, ["Customer_Count", "Average_Recency", "Average_Frequency",
                "Average_Monetary", "Cluster_Revenue"]),
    (rules, ["confidence", "lift", "support"]),
]:
    for col in cols:
        if col in frame.columns:
            frame[col] = pd.to_numeric(frame[col], errors="coerce")

monthly["Invoice_Year_Month"] = monthly["Invoice_Year_Month"].astype(str)
country = country.sort_values("Total_Revenue", ascending=False)
products = products.sort_values("Total_Revenue", ascending=False)

# ============================================================
# REUSABLE HELPERS
# ============================================================
PALETTE = ["#4F46E5", "#06B6D4", "#A855F7", "#EC4899",
           "#10B981", "#F59E0B", "#F97316", "#64748B"]

def money(value):
    return f"£{value:,.2f}"

def kpi_card(label, value, hint, style):
    st.markdown(
        f"""
        <div class="kpi {style}">
            <div class="label">{label}</div>
            <div class="value">{value}</div>
            <div class="hint">{hint}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

def section_header(title, subtitle=None):
    st.markdown(f'<div class="section-title">{title}</div>', unsafe_allow_html=True)
    if subtitle:
        st.caption(subtitle)

def chart_layout(fig, height=390):
    fig.update_layout(
        height=height,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(255,255,255,0.88)",
        font=dict(family="DM Sans", color="#34365f"),
        margin=dict(l=18, r=18, t=55, b=18),
        title=dict(font=dict(size=17, color="#27285d")),
        legend=dict(orientation="h", yanchor="bottom", y=1.02,
                    xanchor="right", x=1),
    )
    fig.update_xaxes(showgrid=False, linecolor="#e5e7f2")
    fig.update_yaxes(gridcolor="#edf0f7", zeroline=False)
    return fig

def parse_items(value):
    if pd.isna(value):
        return []
    text = str(value).strip()
    try:
        parsed = ast.literal_eval(text)
        if isinstance(parsed, (list, tuple, set)):
            return [str(x) for x in parsed]
    except (ValueError, SyntaxError):
        pass
    return [x.strip() for x in text.split(",") if x.strip()]

# ============================================================
# SIDEBAR
# ============================================================
with st.sidebar:
    st.markdown("## 🛍️ E-COMMERCE")
    st.markdown("### Intelligence Studio")
    st.caption("BIG DATA ANALYTICS")
    st.markdown("---")
    page = st.radio(
        "NAVIGATION",
        [
            "Executive Overview",
            "Sales Intelligence",
            "Product & Market",
            "Customer Segmentation",
            "Market Basket Analysis",
            "Recommendation Explorer",
        ],
        label_visibility="visible",
    )
    st.markdown("---")
    st.markdown("**Dataset**")
    st.caption("UCI Online Retail")
    st.caption("Historical transaction analysis")
    st.markdown("---")
    st.caption("Built with PySpark · Streamlit · Plotly")

# ============================================================
# HERO HEADER
# ============================================================
st.markdown(
    """
    <div class="hero">
      <h1>🛍️ E-Commerce Intelligence Dashboard</h1>
      <p>From large-scale transaction processing to actionable business insights</p>
    </div>
    """,
    unsafe_allow_html=True,
)

# ============================================================
# 1. EXECUTIVE OVERVIEW
# ============================================================
if page == "Executive Overview":
    section_header("Executive Snapshot", "A high-level view of the processed retail dataset.")

    k1, k2, k3 = st.columns(3)
    with k1:
        kpi_card("Total Revenue", money(summary["Total_Revenue"]), "Recorded sales revenue", "kpi1")
    with k2:
        kpi_card("Invoices", f'{int(summary["Total_Invoices"]):,}', "Distinct transactions", "kpi2")
    with k3:
        kpi_card("Cleaned Records", f'{int(summary["Total_Transactions"]):,}', "Rows retained after cleaning", "kpi3")

    k4, k5, k6 = st.columns(3)
    with k4:
        kpi_card("Units Sold", f'{int(summary["Total_Units_Sold"]):,}', "Total quantity sold", "kpi4")
    with k5:
        kpi_card("Customers", f'{int(summary["Identified_Customers"]):,}', "Customers with an ID", "kpi5")
    with k6:
        kpi_card("Unique Products", f'{int(summary["Unique_Products"]):,}', "Distinct products", "kpi6")

    st.write("")
    left, right = st.columns([1.55, 1])
    with left:
        section_header("Revenue Performance", "Monthly revenue across the dataset period.")
        fig = px.area(
            monthly, x="Invoice_Year_Month", y="Monthly_Revenue",
            markers=True, color_discrete_sequence=["#635BDB"],
            title="Monthly Revenue Trend (£)",
        )
        fig.update_traces(line=dict(width=3), fillcolor="rgba(99,91,219,.16)")
        st.plotly_chart(chart_layout(fig, 370), use_container_width=True)
    with right:
        section_header("Revenue by Leading Markets")
        top_countries = country.head(6).sort_values("Total_Revenue")
        fig = px.bar(
            top_countries, x="Total_Revenue", y="Country", orientation="h",
            color="Total_Revenue", color_continuous_scale=["#A5B4FC", "#4F46E5"],
            title="Top 6 Countries by Revenue",
        )
        fig.update_layout(coloraxis_showscale=False)
        st.plotly_chart(chart_layout(fig, 370), use_container_width=True)

    st.markdown(
        '<div class="insight"><b>Business insight:</b> Monthly revenue peaks toward the end of 2011. '
        'December 2011 is a partial month in this dataset, so compare it carefully with full months.</div>',
        unsafe_allow_html=True,
    )

# ============================================================
# 2. SALES INTELLIGENCE
# ============================================================
elif page == "Sales Intelligence":
    section_header("Sales Intelligence", "Explore monthly and hourly sales patterns.")

    months = sorted(monthly["Invoice_Year_Month"].dropna().unique().tolist())
    month_options = ["All months"] + months
    selected_month = st.selectbox("Select month", month_options, index=0)
    if selected_month == "All months":
        mdf = monthly.copy()
    else:
        mdf = monthly[monthly["Invoice_Year_Month"] == selected_month].copy()

    st.caption(
        "Showing all available months." if selected_month == "All months"
        else f"Showing sales results for {selected_month}."
    )

    left, right = st.columns(2)
    with left:
        fig = px.bar(
            mdf, x="Invoice_Year_Month", y="Monthly_Revenue",
            color="Monthly_Revenue", color_continuous_scale=["#C4B5FD", "#6D28D9"],
            labels={"Monthly_Revenue": "Revenue (£)", "Invoice_Year_Month": "Month"},
            title="Monthly Revenue by Selected Month",
        )
        fig.update_layout(coloraxis_showscale=False)
        st.plotly_chart(chart_layout(fig), use_container_width=True)
    with right:
        fig = px.line(
            mdf, x="Invoice_Year_Month", y="Monthly_Quantity",
            markers=True, color_discrete_sequence=["#0891B2"],
            labels={"Monthly_Quantity": "Units", "Invoice_Year_Month": "Month"},
            title="Monthly Units Sold",
        )
        fig.update_traces(line=dict(width=3))
        st.plotly_chart(chart_layout(fig), use_container_width=True)

    section_header("Intraday Activity", "Invoice volume and revenue by hour of day.")
    a, b = st.columns(2)
    with a:
        fig = px.bar(
            hourly, x="Hour", y="Total_Invoices",
            color="Total_Invoices", color_continuous_scale=["#99F6E4", "#0F766E"],
            labels={"Total_Invoices": "Invoices", "Hour": "Hour of day"},
            title="Number of Invoices by Hour",
        )
        fig.update_layout(coloraxis_showscale=False)
        st.plotly_chart(chart_layout(fig), use_container_width=True)
    with b:
        fig = px.area(
            hourly, x="Hour", y="Hourly_Revenue",
            markers=True, color_discrete_sequence=["#EC4899"],
            labels={"Hourly_Revenue": "Revenue (£)", "Hour": "Hour of day"},
            title="Revenue by Hour of Day (£)",
        )
        st.plotly_chart(chart_layout(fig), use_container_width=True)

    st.download_button(
        "⬇️ Download monthly sales CSV",
        mdf.to_csv(index=False).encode("utf-8"),
        "filtered_monthly_sales.csv",
        "text/csv",
    )

# ============================================================
# 3. PRODUCT & MARKET
# ============================================================
elif page == "Product & Market":
    section_header("Product & Market Intelligence", "Identify high-performing products and geographic markets.")

    top_n = st.slider("Number of products to display", 5, 25, 10)
    top_products = products.nlargest(top_n, "Total_Revenue").sort_values("Total_Revenue").copy()
    # Display both the product name and its stock/product code on the chart.
    top_products["Product_Label"] = (
        top_products["Description"].fillna("Unknown product").astype(str)
        + " (" + top_products["StockCode"].fillna("No code").astype(str) + ")"
    )

    left, right = st.columns([1.2, 1])
    with left:
        fig = px.bar(
            top_products, x="Total_Revenue", y="Product_Label", orientation="h",
            color="Total_Revenue", color_continuous_scale=["#FBCFE8", "#BE185D"],
            hover_data=["StockCode", "Total_Units_Sold"],
            labels={"Total_Revenue": "Revenue (£)", "Product_Label": "Product name (product code)"},
            title="Top Products by Revenue — Name and Product Code",
        )
        fig.update_layout(coloraxis_showscale=False)
        st.plotly_chart(chart_layout(fig, 520), use_container_width=True)
    with right:
        top_countries = country.head(10).copy()
        fig = px.pie(
            top_countries, names="Country", values="Total_Revenue",
            hole=0.58, color_discrete_sequence=PALETTE,
            title="Revenue Share by Top 10 Countries",
        )
        fig.update_traces(textposition="inside", textinfo="percent")
        fig = chart_layout(fig, 520)
        # Put the country legend below the pie and reserve space for the title.
        fig.update_layout(
            title=dict(text="Revenue Share by Top 10 Countries", x=0.5, y=0.98),
            legend=dict(orientation="h", yanchor="top", y=-0.12,
                        xanchor="center", x=0.5),
            margin=dict(l=18, r=18, t=85, b=95),
        )
        st.plotly_chart(fig, use_container_width=True)

    section_header("Country Performance")
    selected_country = st.selectbox("Choose a country", ["All countries"] + country["Country"].dropna().tolist())
    country_view = country if selected_country == "All countries" else country[country["Country"] == selected_country]
    st.dataframe(
        country_view.style.format({
            "Total_Revenue": "£{:,.2f}",
            "Total_Quantity": "{:,.0f}",
            "Total_Invoices": "{:,.0f}",
        }),
        use_container_width=True,
        hide_index=True,
    )
    st.download_button(
        "⬇️ Download product results",
        products.to_csv(index=False).encode("utf-8"),
        "product_analysis.csv",
        "text/csv",
    )

# ============================================================
# 4. CUSTOMER SEGMENTATION
# ============================================================
elif page == "Customer Segmentation":
    section_header("Customer Intelligence", "RFM measures and K-Means customer groups.")

    c1, c2 = st.columns(2)
    with c1:
        fig = px.pie(
            clusters, names="Cluster", values="Customer_Count", hole=.55,
            color_discrete_sequence=["#6366F1", "#10B981"],
            title="Customer Count by K-Means Cluster",
        )
        st.plotly_chart(chart_layout(fig), use_container_width=True)
    with c2:
        fig = px.bar(
            clusters, x="Cluster", y="Cluster_Revenue",
            color="Cluster", color_discrete_sequence=["#A855F7", "#06B6D4"],
            labels={"Cluster_Revenue": "Cluster revenue (£)"},
            title="Revenue by K-Means Cluster",
        )
        st.plotly_chart(chart_layout(fig), use_container_width=True)

    st.markdown(
        '<div class="insight"><b>Interpretation:</b> Compare recency, frequency and monetary averages '
        'to understand the differences between the two clusters. Cluster labels describe patterns in '
        'this dataset; they are not guaranteed predictions of future behaviour.</div>',
        unsafe_allow_html=True,
    )

    section_header("Cluster Profile")
    display_clusters = clusters.rename(columns={
        "Average_Recency": "Avg Recency (days)",
        "Average_Frequency": "Avg Frequency",
        "Average_Monetary": "Avg Monetary (£)",
        "Cluster_Revenue": "Cluster Revenue (£)",
    })
    st.dataframe(display_clusters, use_container_width=True, hide_index=True)

    st.markdown("### Explore individual customers")
    segments = ["All segments"] + sorted(customers["Customer_Segment"].dropna().unique().tolist())
    segment = st.selectbox("Customer segment", segments)
    cdf = customers if segment == "All segments" else customers[customers["Customer_Segment"] == segment]
    st.caption(f"{len(cdf):,} customers in the selected view")
    st.dataframe(cdf.head(500), use_container_width=True, hide_index=True)
    st.download_button(
        "⬇️ Download customer segment data",
        cdf.to_csv(index=False).encode("utf-8"),
        "customer_segments_filtered.csv",
        "text/csv",
    )

# ============================================================
# 5. MARKET BASKET ANALYSIS
# ============================================================
elif page == "Market Basket Analysis":
    section_header("Market Basket Analysis", "Frequent itemsets and product-to-product association rules.")

    x1, x2, x3 = st.columns(3)
    x1.metric("Frequent Itemsets", f"{len(itemsets):,}")
    x2.metric("Association Rules", f"{len(rules):,}")
    x3.metric("Highest Lift", f'{rules["lift"].max():.2f}' if not rules.empty else "N/A")

    st.markdown("### Frequent itemsets")
    st.dataframe(itemsets, use_container_width=True, hide_index=True)

    st.markdown("### Association rule explorer")
    st.caption("Rules are ordered by Lift, highest first. Higher Lift indicates a stronger positive association relative to independent purchasing.")
    min_conf = st.slider("Minimum confidence", 0.0, 1.0, 0.30, 0.05)
    min_lift = st.slider("Minimum lift", 0.0, float(max(2, rules["lift"].max())), 1.0, 0.5)
    rule_view = rules[(rules["confidence"] >= min_conf) & (rules["lift"] >= min_lift)].copy()
    rule_view = rule_view.sort_values("lift", ascending=False).reset_index(drop=True)

    st.success(f"{len(rule_view):,} rules match the selected filters.")
    st.dataframe(
        rule_view.style.format({
            "confidence": "{:.2%}",
            "lift": "{:.2f}",
            "support": "{:.2%}",
        }),
        use_container_width=True,
        hide_index=True,
    )

    if not rule_view.empty:
        best = rule_view.iloc[0]
        st.markdown(
            f'<div class="insight"><b>Top rule in this filtered view:</b> '
            f'{best["antecedent"]} → {best["consequent"]} &nbsp; | &nbsp; '
            f'Confidence: {best["confidence"]:.2%} &nbsp; | &nbsp; '
            f'Lift: {best["lift"]:.2f} &nbsp; | &nbsp; '
            f'Support: {best["support"]:.2%}</div>',
            unsafe_allow_html=True,
        )
    st.download_button(
        "⬇️ Download filtered association rules",
        rule_view.to_csv(index=False).encode("utf-8"),
        "association_rules_filtered.csv",
        "text/csv",
    )

# ============================================================
# 6. RECOMMENDATION EXPLORER
# ============================================================
elif page == "Recommendation Explorer":
    section_header("Product Recommendation Explorer", "Explore the purchased and recommended item codes for an invoice.")

    rec = recommendations.copy()
    rec["InvoiceNo"] = rec["InvoiceNo"].astype(str)
    invoice_ids = sorted(rec["InvoiceNo"].dropna().unique().tolist())
    chosen_invoice = st.selectbox("Select an invoice number", invoice_ids)

    selected = rec[rec["InvoiceNo"] == chosen_invoice].head(1)
    if not selected.empty:
        row = selected.iloc[0]
        purchased = parse_items(row["Purchased_Items"])
        suggested = parse_items(row["Recommended_Items"])

        p1, p2 = st.columns(2)
        with p1:
            st.markdown("#### 🧺 Purchased item codes")
            st.info(", ".join(purchased) if purchased else "No purchased item codes available.")
            st.metric("Purchased items", len(purchased))
        with p2:
            st.markdown("#### ✨ Recommended item codes")
            if suggested:
                st.success(", ".join(suggested))
            else:
                st.warning("No recommendation is available for this invoice.")
            st.metric("Recommended items", len(suggested))

        st.markdown(
            '<div class="insight"><b>How to interpret:</b> Recommendations are generated from '
            'association patterns learned from historical baskets. Product codes are shown because '
            'the recommendation output contains item codes.</div>',
            unsafe_allow_html=True,
        )

    st.markdown("### Recommendation coverage")
    available = rec["Recommended_Items"].notna().sum()
    no_result = rec["Recommended_Items"].isna().sum()
    coverage = pd.DataFrame({
        "Recommendation status": ["Recommendations available", "No recommendation"],
        "Invoices": [available, no_result],
    })
    fig = px.pie(
        coverage, names="Recommendation status", values="Invoices",
        hole=.55, color_discrete_sequence=["#10B981", "#F59E0B"],
        title="Invoice Recommendation Availability",
    )
    st.plotly_chart(chart_layout(fig, 350), use_container_width=True)

    st.download_button(
        "⬇️ Download recommendations",
        rec.to_csv(index=False).encode("utf-8"),
        "recommendations.csv",
        "text/csv",
    )

# ============================================================
# FOOTER
# ============================================================
st.markdown("---")
st.markdown(
    "<div style='text-align:center;color:#77789a;padding:8px;'>"
    "E-Commerce Big Data Analytics · Apache PySpark · Streamlit · Plotly"
    "<br>Historical UCI Online Retail dataset — not a live transaction feed"
    "</div>",
    unsafe_allow_html=True,
)
