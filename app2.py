import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go




# ==========================
# PAGE CONFIG
# ==========================
st.set_page_config(
    page_title="MindScope Analytics",
    page_icon="🧠",
    layout="wide",
)

# ==========================
# CUSTOM CSS
# ==========================
st.markdown("""
<style>

.main {
    background-color: #0B1026;
}

[data-testid="stSidebar"] {
    background-color: #111936;
}

.block-container {
    padding-top: 1.5rem;
}

.metric-card {
    background: rgba(23,31,61,0.85);
    padding: 20px;
    border-radius: 18px;
    border: 1px solid rgba(255,255,255,0.08);
    backdrop-filter: blur(10px);
}

.dashboard-title {
    font-size: 40px;
    font-weight: bold;
    color: white;
}

.dashboard-subtitle {
    color: #B8C1EC;
    margin-bottom: 25px;
}

hr {
    border: 1px solid #242D52;
}

</style>
""", unsafe_allow_html=True)

# ==========================
# LOAD DATA
# ==========================
@st.cache_data
def load_data():
    return pd.read_csv(
        "Dataset/Teen_Mental_Health_Dataset_clean.csv"
    )

try:
    df = load_data()

except Exception as e:
    st.error(
        f"Dataset tidak ditemukan.\n\n{e}"
    )
    st.stop()

# ==========================
# SIDEBAR
# ==========================
st.sidebar.title("🧠 MindScope Analytics")

st.sidebar.markdown("---")

# st.sidebar.success(
#     "Dataset Loaded Successfully"
# )

st.sidebar.markdown(
    """
    ### Dataset
    
    Teen Mental Health Dataset
    """
)

st.sidebar.markdown("---")

# st.sidebar.info(
#     "Overview dan Insights tersedia melalui folder pages/"
# )

# ==========================
# HEADER
# ==========================
st.markdown(
    """
    <div class="dashboard-title">
    🧠 MindScope Analytics
    </div>
    """,
    unsafe_allow_html=True
)

st.markdown(
    """
    <div class="dashboard-subtitle">
    Teen Mental Health Monitoring Dashboard
    </div>
    """,
    unsafe_allow_html=True
)

# ==========================
# KPI SECTION
# ==========================
total_records = len(df)

avg_age = round(df["age"].mean(), 1)

avg_sleep = round(df["sleep_hours"].mean(), 1)

avg_social = round(
    df["daily_social_media_hours"].mean(),
    1
)

col1, col2, col3, col4 = st.columns(4)

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "📄 Total Rows",
        f"{len(df):,}"
    )

with col2:
    st.metric(
        "📊 Total Columns",
        len(df.columns)
    )

with col3:
    st.metric(
        "⚠ Missing Values",
        int(df.isnull().sum().sum())
    )

with col4:
    st.metric(
        "🔁 Duplicate Rows",
        int(df.duplicated().sum())
    )

st.markdown("---")

# ==========================
# CHARTS ROW 1
# ==========================
left, right = st.columns(2)

with left:

    fig_hist = px.histogram(
        df,
        x="daily_social_media_hours",
        nbins=20,
        title="Daily Social Media Usage"
    )

    fig_hist.update_layout(
        template="plotly_dark",
        height=450
    )

    st.plotly_chart(
        fig_hist,
        use_container_width=True
    )

with right:

    addiction_count = (
        df["addiction_level_group"]
        .value_counts()
        .reset_index()
    )

    addiction_count.columns = [
        "Group",
        "Count"
    ]

    fig_pie = px.pie(
        addiction_count,
        names="Group",
        values="Count",
        hole=0.5,
        title="Addiction Level Distribution"
    )

    fig_pie.update_layout(
        template="plotly_dark",
        height=450
    )

    st.plotly_chart(
        fig_pie,
        use_container_width=True
        
    )
    

# ==========================
# CHARTS ROW 2
# ==========================
left2, right2 = st.columns(2)

with left2:

    st.subheader("🛡️ Active Buffer Analysis")

    required_cols = [
        'daily_social_media_hours',
        'physical_activity',
        'stress_level'
    ]

    if all(col in df.columns for col in required_cols):

        df_active_buffer = df[
            df['daily_social_media_hours'] > 5
        ].copy()

        if len(df_active_buffer) > 0:

            df_grouped = (
                df_active_buffer
                .groupby(
                    ['physical_activity', 'stress_level']
                )
                .size()
                .reset_index(name='Jumlah Remaja')
            )

            fig_buffer = px.bar(
                df_grouped,
                x='physical_activity',
                y='Jumlah Remaja',
                color='stress_level',
                barmode='stack',
                template='plotly_dark',
                color_discrete_sequence=[
                    '#A29BFE',
                    '#6C63FF',
                    '#FF7675'
                ]
            )

            fig_buffer.update_layout(
                title="Physical Activity vs Stress Level",
                height=450,
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)'
            )

            st.plotly_chart(
                fig_buffer,
                use_container_width=True
            )

            # st.info(
            #     """
            #     💡 Insight:

            #     Grafik menunjukkan distribusi tingkat stres
            #     pada remaja yang menggunakan media sosial
            #     lebih dari 5 jam per hari.

            #     Aktivitas fisik dapat membantu mengurangi
            #     dampak negatif penggunaan media sosial,
            #     namun tidak selalu mampu menghilangkan
            #     tingkat stres yang tinggi.
            #     """
            # )

        else:
            st.warning(
                "Tidak ada data dengan penggunaan media sosial > 5 jam."
            )

    else:
        st.warning(
            "Kolom yang dibutuhkan tidak ditemukan."
        )

with right2:

    depression = (
        df["depression_label"]
        .value_counts()
        .reset_index()
    )

    depression.columns = [
        "Status",
        "Count"
    ]

    fig_dep = px.bar(
        depression,
        x="Status",
        y="Count",
        title="Depression Label Distribution"
    )

    fig_dep.update_layout(
        template="plotly_dark",
        height=450
    )

    st.plotly_chart(
        fig_dep,
        use_container_width=True
    )

st.markdown("---")

# ==========================
# HEATMAP
# ==========================
st.subheader("Correlation Heatmap")

numeric_df = df.select_dtypes(
    include=["int64", "float64"]
)

corr = numeric_df.corr()

fig_heatmap = px.imshow(
    corr,
    text_auto=True,
    aspect="auto",
    color_continuous_scale="Purples"
)

fig_heatmap.update_layout(
    template="plotly_dark",
    height=700
)

st.plotly_chart(
    fig_heatmap,
    use_container_width=True
)

# ==========================
# QUICK INSIGHTS
# ==========================
st.markdown("---")

st.subheader("Quick Insights")

colA, colB = st.columns(2)

with colA:

    st.info(
        f"""
        📱 Average social media usage:
        {avg_social} hours/day
        """
    )

    st.info(
        f"""
        😴 Average sleep duration:
        {avg_sleep} hours/day
        """
    )

with colB:

    depression_rate = round(
        (
            df["depression_label"]
            .value_counts(normalize=True)
            .max()
        ) * 100,
        1
    )

    st.warning(
        f"""
        🧠 Dominant depression category:
        {depression_rate}%
        """
    )

    # st.success(
    #     """
    #     ✔ Dataset loaded successfully
    #     and ready for analysis.
    #     """
    # )