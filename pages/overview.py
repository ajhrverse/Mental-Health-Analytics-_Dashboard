import streamlit as st
import pandas as pd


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


st.set_page_config(
    page_title="Overview",
    page_icon="📊",
    layout="wide"
)

@st.cache_data
def load_data():
    return pd.read_csv(
        "Dataset/Teen_Mental_Health_Dataset_clean.csv"
    )

df = load_data()

st.title("📊 Dataset Overview")

st.markdown(
    "Explore dataset structure, quality, and statistics."
)

# ==========================
# KPI
# ==========================
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Rows",
        len(df)
    )

with col2:
    st.metric(
        "Columns",
        len(df.columns)
    )

with col3:
    st.metric(
        "Missing Values",
        int(df.isnull().sum().sum())
    )

with col4:
    st.metric(
        "Duplicate Rows",
        int(df.duplicated().sum())
    )

st.divider()

# ==========================
# PREVIEW
# ==========================
st.subheader("Dataset Preview")

st.dataframe(
    df,
    use_container_width=True
)

# ==========================
# DATA TYPES
# ==========================
st.subheader("Column Information")

info_df = pd.DataFrame({
    "Column": df.columns,
    "Data Type": df.dtypes.astype(str),
    "Non Null Count": df.count()
})

st.dataframe(
    info_df,
    use_container_width=True
)

# ==========================
# DESCRIPTIVE STATISTICS
# ==========================
st.subheader("Statistical Summary")

st.dataframe(
    df.describe(),
    use_container_width=True
)

# ==========================
# MISSING VALUES
# ==========================
st.subheader("Missing Values")

missing_df = pd.DataFrame({
    "Column": df.columns,
    "Missing Count": df.isnull().sum(),
})

st.dataframe(
    missing_df,
    use_container_width=True
)