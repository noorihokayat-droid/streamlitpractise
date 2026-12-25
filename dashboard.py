import streamlit as st
import pandas as pd
import plotly.express as px
import statistics

# ==========================================
# PAGE SETTINGS
# ==========================================

st.set_page_config(
    page_title="Sales Analytics Pro",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# WEBSITE CSS DESIGN
# ==========================================

st.markdown("""
<style>

/* Main Website Background */
.stApp {
    background: linear-gradient(
        135deg,
        #0f172a 0%,
        #312e81 50%,
        #581c87 100%
    );
    background-attachment: fixed;
}

/* Website Font */
html, body, [class*="css"] {
    font-family: 'Segoe UI', 'Trebuchet MS', Arial, sans-serif;
}

/* Main Container */
.block-container {
    max-width: 1350px;
    padding: 2rem 2rem 3rem;
}

/* Sidebar Background */
[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #111827,
        #312e81
    );
    border-right: 1px solid #6366f1;
}

/* Sidebar Text */
[data-testid="stSidebar"] * {
    color: #f8fafc;
}

/* Headings */
h1, h2, h3 {
    color: white !important;
    font-family: 'Segoe UI', sans-serif;
    font-weight: 800 !important;
    letter-spacing: -0.5px;
}

/* Main Title */
.main-title {
    font-size: clamp(30px, 5vw, 52px);
    font-weight: 900;
    color: white;
    text-align: center;
    letter-spacing: -1px;
    margin: 0;
}

/* Subtitle */
.subtitle {
    text-align: center;
    color: #c7d2fe;
    font-size: 17px;
    margin-top: 10px;
    margin-bottom: 30px;
}

/* Metric Cards */
[data-testid="stMetric"] {
    background: linear-gradient(
        135deg,
        #ffffff,
        #eef2ff
    );
    padding: 25px;
    border-radius: 22px;
    border: 1px solid #c7d2fe;
    box-shadow: 0 10px 30px rgba(0,0,0,0.25);
}

/* Metric Labels */
[data-testid="stMetricLabel"] p {
    color: #4338ca !important;
    font-size: 16px;
    font-weight: 700;
}

/* Metric Values */
[data-testid="stMetricValue"] {
    color: #111827 !important;
    font-size: 32px;
    font-weight: 800;
}

/* Calculation Cards */
.info-card {
    background: linear-gradient(
        135deg,
        #ffffff,
        #f5f3ff
    );
    border-radius: 20px;
    padding: 25px 15px;
    text-align: center;
    margin-bottom: 15px;
    box-shadow: 0 8px 25px rgba(0,0,0,0.2);
    border-bottom: 5px solid #8b5cf6;
    overflow-wrap: anywhere;
}

.info-card h3 {
    color: #6366f1 !important;
    font-size: 17px;
    margin-bottom: 12px;
}

.info-card h2 {
    color: #111827 !important;
    font-size: 29px;
}

/* Sidebar Heading */
.sidebar-title {
    font-size: 26px;
    font-weight: 900;
    color: white;
    text-align: center;
    padding: 20px 0;
}

/* Buttons */
.stButton > button,
.stDownloadButton > button {
    background: linear-gradient(
        90deg,
        #7c3aed,
        #4f46e5
    );
    color: white;
    border-radius: 12px;
    border: none;
    font-weight: 700;
    padding: 12px;
    width: 100%;
}

.stButton > button:hover,
.stDownloadButton > button:hover {
    background: #6d28d9;
    color: white;
}

/* Divider */
hr {
    border-color: #818cf8;
}

/* Responsive Mobile */
@media (max-width: 768px) {

    .block-container {
        padding: 1rem 0.75rem 2rem;
    }

    .main-title {
        font-size: 30px;
    }

    .subtitle {
        font-size: 14px;
    }

    [data-testid="stMetric"] {
        padding: 15px;
    }

    .info-card {
        padding: 18px 10px;
    }

    .info-card h2 {
        font-size: 23px;
    }
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# LOAD EXCEL DATA
# ==========================================

df = pd.read_excel(
    r"E:\tops\data_analytics\module-3-python\project\weekly-sales-app-sreamlit\Weekly_Sales_Summary.xlsx",
    sheet_name="SalesData"
)

df.columns = df.columns.str.strip()

required_columns = ["Product", "Day", "Sales"]

missing = [
    col for col in required_columns
    if col not in df.columns
]

if missing:
    st.error(f"Missing columns: {missing}")
    st.write(df.columns.tolist())
    st.stop()

df["Sales"] = pd.to_numeric(
    df["Sales"],
    errors="coerce"
)

df = df.dropna(subset=["Sales"])

if df.empty:
    st.error("No valid sales data found!")
    st.stop()


# ==========================================
# SIDEBAR NAVIGATION
# ==========================================

with st.sidebar:

    st.markdown(
        '<div class="sidebar-title">📊 SALES PRO</div>',
        unsafe_allow_html=True
    )

    st.caption("Your Smart Analytics Workspace")

    st.divider()

    st.subheader("🧭 Navigation")

    page = st.radio(
        "Choose Section",
        [
            "🏠 Dashboard",
            "📊 Sales Analytics",
            "📋 Sales Data"
        ]
    )

    st.divider()

    st.subheader("🔎 Filter Sales")

    selected_days = st.multiselect(
        "📅 Select Days",
        options=df["Day"].dropna().unique().tolist(),
        default=df["Day"].dropna().unique().tolist()
    )

    selected_products = st.multiselect(
        "🛍️ Select Products",
        options=df["Product"].dropna().unique().tolist(),
        default=df["Product"].dropna().unique().tolist()
    )

    st.divider()

    st.info("💡 Use filters to explore your weekly sales.")

    st.caption("💜 Sales Analytics Pro")


# ==========================================
# FILTER DATA
# ==========================================

filtered_df = df[
    df["Day"].isin(selected_days)
    & df["Product"].isin(selected_products)
].copy()

if filtered_df.empty:
    st.warning("No sales records match the selected filters.")
    st.stop()


# ==========================================
# SALES CALCULATIONS
# ==========================================

total_sales = filtered_df["Sales"].sum()

max_sales = filtered_df["Sales"].max()

min_sales = filtered_df["Sales"].min()

mean_sales = filtered_df["Sales"].mean()

median_sales = statistics.median(filtered_df["Sales"])

if filtered_df["Sales"].value_counts().max() > 1:
    mode_sales = ", ".join(
        str(x) for x in filtered_df["Sales"].mode()
    )
else:
    mode_sales = "No Mode"

if len(filtered_df) >= 2:
    std_sales = statistics.stdev(filtered_df["Sales"])
else:
    std_sales = 0

best_row = filtered_df.loc[
    filtered_df["Sales"].idxmax()
]

lowest_row = filtered_df.loc[
    filtered_df["Sales"].idxmin()
]


# ==========================================
# CARD FUNCTION
# ==========================================

def show_card(title, value, icon):

    st.markdown(
        f"""
        <div class="info-card">
            <h3>{icon} {title}</h3>
            <h2>{value}</h2>
        </div>
        """,
        unsafe_allow_html=True
    )


# ==========================================
# DASHBOARD HOME PAGE
# ==========================================

if page == "🏠 Dashboard":

    st.markdown(
        '<div class="main-title">🚀 SALES ANALYTICS PRO</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">'
        'Smart Weekly Sales Dashboard | Business Insights'
        '</div>',
        unsafe_allow_html=True
    )

    st.success("✅ Your Sales Dashboard is Ready!")

    st.divider()

    st.header("💎 Sales Overview")

    c1, c2, c3 = st.columns(3)

    with c1:
        st.metric(
            "💰 Total Sales",
            f"{total_sales:,.0f} Units"
        )

    with c2:
        st.metric(
            "📈 Highest Sales",
            f"{max_sales:.0f} Units"
        )

    with c3:
        st.metric(
            "📉 Lowest Sales",
            f"{min_sales:.0f} Units"
        )

    st.divider()

    st.header("🧮 Mathematical Analysis")

    c1, c2, c3 = st.columns(3)

    with c1:
        show_card(
            "Mean Sales",
            f"{mean_sales:.2f}",
            "📊"
        )

    with c2:
        show_card(
            "Median Sales",
            f"{median_sales:.2f}",
            "🎯"
        )

    with c3:
        show_card(
            "Mode Sales",
            mode_sales,
            "🏆"
        )

    c4, c5, c6 = st.columns(3)

    with c4:
        show_card(
            "Standard Deviation",
            f"{std_sales:.2f}",
            "📉"
        )

    with c5:
        show_card(
            "Best Selling Day",
            best_row["Day"],
            "🥇"
        )

    with c6:
        show_card(
            "Best Selling Product",
            best_row["Product"],
            "🛍️"
        )

    st.divider()

    st.header("🏅 Best & Lowest Sales")

    col1, col2 = st.columns(2)

    with col1:
        show_card(
            "Highest Sales Product",
            best_row["Product"],
            "🔥"
        )

    with col2:
        show_card(
            "Lowest Sales Product",
            lowest_row["Product"],
            "❄️"
        )


# ==========================================
# SALES ANALYTICS PAGE
# ==========================================

elif page == "📊 Sales Analytics":

    st.title("📊 Sales Analytics")

    st.write("Explore your weekly sales performance.")

    st.divider()

    chart1, chart2 = st.columns(2)

    with chart1:

        pie_fig = px.pie(
            filtered_df,
            names="Day",
            values="Sales",
            hole=0.45,
            title="Weekly Sales Distribution",
            color_discrete_sequence=px.colors.qualitative.Bold
        )

        pie_fig.update_layout(
            autosize=True,
            paper_bgcolor="#ffffff",
            font_color="#111827",
            margin=dict(l=10, r=10, t=65, b=20)
        )

        st.plotly_chart(
            pie_fig,
            use_container_width=True
        )

    with chart2:

        bar_fig = px.bar(
            filtered_df,
            x="Day",
            y="Sales",
            color="Sales",
            title="Daily Sales Performance",
            color_continuous_scale="Viridis"
        )

        bar_fig.update_layout(
            autosize=True,
            paper_bgcolor="#ffffff",
            plot_bgcolor="#ffffff",
            font_color="#111827",
            margin=dict(l=10, r=10, t=65, b=20)
        )

        st.plotly_chart(
            bar_fig,
            use_container_width=True
        )

    st.divider()

    st.header("📈 Sales Trend")

    day_order = [
        "Monday", "Tuesday", "Wednesday",
        "Thursday", "Friday", "Saturday", "Sunday"
    ]

    daily_sales = filtered_df.groupby(
        "Day",
        as_index=False
    )["Sales"].sum()

    daily_sales["Day"] = pd.Categorical(
        daily_sales["Day"],
        categories=day_order,
        ordered=True
    )

    daily_sales = daily_sales.sort_values("Day")

    line_fig = px.line(
        daily_sales,
        x="Day",
        y="Sales",
        markers=True,
        title="Weekly Sales Trend"
    )

    line_fig.update_layout(
        paper_bgcolor="#ffffff",
        plot_bgcolor="#ffffff",
        font_color="#111827"
    )

    st.plotly_chart(
        line_fig,
        use_container_width=True
    )


# ==========================================
# SALES DATA PAGE
# ==========================================

elif page == "📋 Sales Data":

    st.title("📋 Weekly Sales Records")

    st.success("✅ Excel Data Loaded Successfully!")

    st.dataframe(
        filtered_df,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    st.header("📥 Download Sales Report")

    csv_data = filtered_df.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        label="📥 Download CSV Report",
        data=csv_data,
        file_name="weekly_sales_report.csv",
        mime="text/csv"
    )


# ==========================================
# WEBSITE FOOTER
# ==========================================

st.divider()

st.markdown(
    """
    <div style="
        text-align:center;
        padding:20px;
        color:#c7d2fe;
        font-size:14px;
        font-weight:600;
    ">
        💜 SALES ANALYTICS PRO 💜
        <br><br>
        Built with Python | Pandas | Plotly | Streamlit
    </div>
    """,
    unsafe_allow_html=True
)