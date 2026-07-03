import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.figure_factory as ff
from utils.gemini_helper import generate_insights

# Page configuration
st.set_page_config(
    page_title="AI Data Analyst",
    page_icon="📊",
    layout="wide"
)

# Title
st.title("📊 AI Data Analyst")

st.markdown("""
Analyze any CSV dataset in seconds.

### Features
- 📋 Dataset overview
- 📊 Summary statistics
- 🧹 Data quality analysis
- 📈 Interactive visualizations
- 🤖 AI-powered insights using Gemini
""")

# Sidebar
st.sidebar.header("Upload Dataset")

uploaded_file = st.sidebar.file_uploader(
    "Choose a CSV file",
    type=["csv"]
)

# --- MAIN LOGIC ---

# 1. Outer IF: Check if a file has been uploaded
if uploaded_file is not None:
    try:
        df = pd.read_csv(uploaded_file)
    except Exception as e:
        st.error(f"Unable to read the CSV file: {e}")
        st.stop()

    st.success("✅ File uploaded successfully!")

    st.subheader("Dataset Preview")
    st.dataframe(df)
    
    col1, col2, col3 = st.columns(3)
    col1.metric("Rows", df.shape[0])
    col2.metric("Columns", df.shape[1])
    col3.metric("Missing Values", df.isnull().sum().sum())

    st.subheader("📌 Column Information")

    info_df = pd.DataFrame({
        "Column": df.columns,
        "Data Type": df.dtypes.astype(str),
        "Missing Values": df.isnull().sum().values
    })
    st.dataframe(info_df, use_container_width=True)  

    # Extract numeric columns for the charts below
    numeric_columns = df.select_dtypes(include=["number"]).columns.tolist()
    
    # --- 1. HISTOGRAM ---
    st.subheader("📈 Histogram")
    if numeric_columns:
        selected_column = st.selectbox(
            "Select a column for Histogram",
            numeric_columns
        )
        fig = px.histogram(
            df,
            x=selected_column,
            nbins=30,
            title=f"Distribution of {selected_column}"
        )
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.warning("No numeric columns found.") 

    # --- 2. BOX PLOT ---
    st.subheader("📦 Box Plot (Outlier Detection)")
    if numeric_columns:
        selected_box = st.selectbox(
            "Select a column for Box Plot",
            numeric_columns,
            key="boxplot"
        )
        fig = px.box(
            df,
            y=selected_box,
            title=f"Box Plot of {selected_box}"
        )
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.warning("No numeric columns found for box plot.")

    # --- 3. CORRELATION HEATMAP ---
    st.subheader("🔥 Correlation Heatmap")
    if len(numeric_columns) >= 2:
        corr = df[numeric_columns].corr()
        fig = ff.create_annotated_heatmap(
            z=corr.values,
            x=list(corr.columns),
            y=list(corr.index),
            annotation_text=corr.round(2).values,
            colorscale="Viridis",
            showscale=True
        )
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.warning("Need at least two numeric columns for a correlation heatmap.") 

    # --- 4. DATA QUALITY REPORT ---
    st.subheader("🧹 Data Quality Report")
    duplicate_rows = df.duplicated().sum()
    memory_usage = df.memory_usage(deep=True).sum() / (1024 * 1024)
    num_numeric = df.select_dtypes(include=["number"]).shape[1]
    num_categorical = df.select_dtypes(include=["object", "category"]).shape[1]

    col1, col2 = st.columns(2)
    col3, col4 = st.columns(2)
    col1.metric("Duplicate Rows", duplicate_rows)
    col2.metric("Memory Usage (MB)", f"{memory_usage:.2f}")
    col3.metric("Numeric Columns", num_numeric)
    col4.metric("Categorical Columns", num_categorical)
    
    # Fixed score calculation logic alignment
    score = 100
    score -= min(duplicate_rows * 2, 20)
    score -= min(df.isnull().sum().sum(), 30)
    score = max(score, 0)

    st.metric("Data Quality Score", f"{score}/100")    

    # Fixed dataset summary alignment
    dataset_summary = f"""
    Dataset Shape:
    Rows: {df.shape[0]}
    Columns: {df.shape[1]}

    Column Names:
    {list(df.columns)}

    Missing Values:
    {df.isnull().sum().to_string()}

    Summary Statistics:
    {df.describe().to_string()}
    """
    
    # --- 5. AI INSIGHTS ---
    st.subheader("🤖 AI Insights")

    # Fixed Gemini analysis button alignment
    if st.button("Analyze Dataset with Gemini"):
        with st.spinner("Gemini is analyzing your dataset..."):
            prompt = f"""
You are an expert data analyst.

Analyze the dataset summary below.

Return your answer in Markdown.

Use these headings:

# Dataset Overview

# Missing Values

# Statistical Insights

# Potential Outliers

# Business Insights

# Recommendations

Keep the explanation simple and professional.

{dataset_summary}
"""
            insights = generate_insights(prompt)
            st.success("Analysis Complete!")
            st.markdown(insights)          

else:
    # Aligns perfectly with: if uploaded_file is not None:
    st.info("👈 Upload a CSV file from the sidebar to begin.")