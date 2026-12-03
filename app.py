import streamlit as st
import pandas as pd
import re

from modules.data_loader import load_csv, get_dataset_info
from modules.database import create_database, run_query
from modules.sql_generator import generate_sql
from modules.ai_insights import generate_insights
from modules.auto_visualization import create_auto_chart
from modules.visualizations import (
    create_bar_chart,
    create_line_chart
)


# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="DataMind AI",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =====================================================
# COLOURFUL INTERFACE STYLING
# =====================================================

st.markdown(
    """
    <style>
    .stApp {
        background: linear-gradient(
            135deg,
            #f5f7ff 0%,
            #eef6ff 50%,
            #f8f5ff 100%
        );
        color: #172554;
    }

    [data-testid="stHeader"] {
        background: rgba(245, 247, 255, 0.85);
    }


    /* =================================================
       SIDEBAR
    ================================================= */

    [data-testid="stSidebar"] {
        background: linear-gradient(
            180deg,
            #172554 0%,
            #312e81 55%,
            #4c1d95 100%
        );
    }

    /* General sidebar text - WHITE */

    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3,
    [data-testid="stSidebar"] p,
    [data-testid="stSidebar"] label,
    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] {
        color: #ffffff !important;
    }

    /* Workspace and AI System headings - BLACK */

    [data-testid="stSidebar"] .sidebar-black-heading {
        color: #ffffff !important;
        font-size: 1.17em;
        font-weight: 700;
        margin-bottom: 0.5rem;
    }

    /* Workspace uploader text - BLACK */

    [data-testid="stSidebar"] [data-testid="stFileUploader"] label,
    [data-testid="stSidebar"] [data-testid="stFileUploader"] label p{
        color: #ffffff !important;
    }

    
    /* Text inside the upload box - BLACK */

    [data-testid="stSidebar"] [data-testid="stFileUploader"] section,
    [data-testid="stSidebar"] [data-testid="stFileUploader"] section * {
        color: #000000 !important;
    }
    

    /* File uploader */

    [data-testid="stSidebar"] [data-testid="stFileUploader"] {
        background: rgba(255, 255, 255, 0.10);
        border: 1px solid rgba(255, 255, 255, 0.25);
        border-radius: 12px;
        padding: 10px;
    }

    [data-testid="stSidebar"] [data-testid="stFileUploader"] button {
        color: #1e3a8a !important;
        background: #ffffff !important;
        border: 1px solid #cbd5e1 !important;
    }

    /* AI System success message - BLACK */

    [data-testid="stSidebar"] [data-testid="stAlert"],
    [data-testid="stSidebar"] [data-testid="stAlert"] p,
    [data-testid="stSidebar"] [data-testid="stAlert"] span,
    [data-testid="stSidebar"] [data-testid="stAlert"] div {
        color: #000000 !important;
    }

    /* AI System details - WHITE */

    [data-testid="stSidebar"] .ai-system-details,
    [data-testid="stSidebar"] .ai-system-details p,
    [data-testid="stSidebar"] .ai-system-details strong {
        color: #ffffff !important;
    }


    /* =================================================
       HEADINGS
    ================================================= */

    h1 {
        color: #1e3a8a !important;
        font-weight: 800 !important;
    }

    h2, h3 {
        color: #312e81 !important;
        font-weight: 700 !important;
    }


    /* =================================================
       METRIC CARDS
    ================================================= */

    [data-testid="stMetric"] {
        background: linear-gradient(
            135deg,
            #ffffff 0%,
            #e0f2fe 100%
        );
        border: 1px solid #bfdbfe;
        border-radius: 16px;
        padding: 16px;
        box-shadow: 0 4px 14px rgba(30, 64, 175, 0.08);
    }

    [data-testid="stMetricLabel"] {
        color: #475569 !important;
        font-weight: 600;
    }

    [data-testid="stMetricValue"] {
        color: #1d4ed8 !important;
        font-weight: 800;
    }


    /* =================================================
       TABS
    ================================================= */

    button[data-baseweb="tab"] {
        color: #4338ca;
        font-weight: 700;
    }

    button[data-baseweb="tab"][aria-selected="true"] {
        color: #1d4ed8 !important;
        border-bottom: 3px solid #2563eb !important;
    }


    /* =================================================
       BUTTONS
    ================================================= */

    .stButton > button,
    .stDownloadButton > button {
        background: linear-gradient(
            90deg,
            #2563eb,
            #7c3aed
        );
        color: white !important;
        border: 0;
        border-radius: 10px;
        font-weight: 700;
        transition: 0.2s ease-in-out;
    }

    .stButton > button:hover,
    .stDownloadButton > button:hover {
        background: linear-gradient(
            90deg,
            #1d4ed8,
            #6d28d9
        );
        border: 0;
        transform: translateY(-1px);
    }


    /* =================================================
       CONTAINERS
    ================================================= */

    [data-testid="stVerticalBlockBorderWrapper"] {
        border-radius: 14px;
        border-color: #c7d2fe;
        background: rgba(255, 255, 255, 0.82);
    }

    [data-testid="stDataFrame"] {
        border: 1px solid #c7d2fe;
        border-radius: 12px;
        overflow: hidden;
    }


    /* =================================================
       ALERTS
    ================================================= */

    [data-testid="stAlert"] {
        border-radius: 12px;
    }


    /* =================================================
       CHAT MESSAGES
    ================================================= */

    [data-testid="stChatMessage"] {
        background: rgba(255, 255, 255, 0.88);
        border: 1px solid #dbeafe;
        border-radius: 14px;
        padding: 12px;
        margin-bottom: 10px;
    }


    /* =================================================
       PROGRESS BAR
    ================================================= */

    [data-testid="stProgressBar"] > div > div > div > div {
        background: linear-gradient(
            90deg,
            #06b6d4,
            #6366f1,
            #a855f7
        );
    }

    </style>
    """,
    unsafe_allow_html=True
)


# =====================================================
# SESSION STATE
# =====================================================

defaults = {
    "messages": [],
    "latest_result": None,
    "latest_sql": None,
    "latest_question": None,
    "latest_insights": None,
    "dataset_name": None
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# =====================================================
# SIDEBAR
# =====================================================

with st.sidebar:

    st.title("📊 DataMind AI")

    st.caption("INTELLIGENT DATA ANALYTICS")

    st.divider()

    # WORKSPACE

    st.markdown(
        '<h3 class="sidebar-black-heading">Workspace</h3>',
        unsafe_allow_html=True
    )

    uploaded_file = st.file_uploader(
        "Upload your dataset",
        type=["csv"],
        key="dataset_upload"
    )

    st.divider()

    # NAVIGATION

    st.subheader("Navigation")

    st.markdown("📊 Dashboard")
    st.markdown("🤖 AI Assistant")
    st.markdown("🗂️ Data Explorer")

    st.divider()

    # AI SYSTEM

    st.markdown(
        '<h3 class="sidebar-black-heading">AI System</h3>',
        unsafe_allow_html=True
    )

    st.success("Ollama is configured")

    st.markdown(
        """
        <div class="ai-system-details">
            <p><strong>Model:</strong> Qwen 2.5 Coder 3B</p>
            <p><strong>Mode:</strong> Local Processing</p>
            <p>Your dataset is processed locally.</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.divider()

    if st.button(
        "Clear Chat History",
        use_container_width=True
    ):

        st.session_state.messages = []
        st.session_state.latest_result = None
        st.session_state.latest_sql = None
        st.session_state.latest_question = None
        st.session_state.latest_insights = None

        st.rerun()

    st.caption("DataMind AI | Version 1.0")


# =====================================================
# MAIN HEADER
# =====================================================

st.title("Welcome to DataMind AI 👋")

st.write(
    "Your intelligent workspace for exploring data, "
    "asking questions and discovering business insights."
)

st.divider()


# =====================================================
# DATASET CHECK
# =====================================================

if uploaded_file is None:

    st.info(
        "Upload a CSV dataset from the sidebar to open "
        "your analytics dashboard."
    )

    st.subheader("Your analytics workspace")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Data Analysis", "Ready")

    with col2:
        st.metric("AI Assistant", "Ready")

    with col3:
        st.metric("Visualizations", "Ready")

    st.markdown("### What you can do with DataMind AI")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.subheader("📁 Explore Data")
        st.write(
            "Upload CSV files, preview records "
            "and inspect data quality."
        )

    with col2:
        st.subheader("🤖 Ask AI")
        st.write(
            "Ask questions in natural language "
            "and generate SQL automatically."
        )

    with col3:
        st.subheader("📈 Discover Insights")
        st.write(
            "Generate charts and understand "
            "important patterns in your data."
        )

    st.stop()


# =====================================================
# LOAD DATASET
# =====================================================

try:

    uploaded_file.seek(0)

    df = load_csv(uploaded_file)

    if df.empty:
        st.error("The uploaded CSV file is empty.")
        st.stop()

    info = get_dataset_info(df)

    st.session_state.dataset_name = uploaded_file.name

except Exception as error:

    st.error(f"Dataset loading failed: {error}")
    st.stop()


# =====================================================
# DATA QUALITY INFORMATION
# =====================================================

missing_count = int(df.isnull().sum().sum())

duplicate_count = int(df.duplicated().sum())

complete_count = max(
    0,
    info["rows"] * info["columns"] - missing_count
)

total_cells = info["rows"] * info["columns"]

quality_percentage = (
    (complete_count / total_cells) * 100
    if total_cells > 0
    else 0
)


# =====================================================
# DATASET HEADER
# =====================================================

st.subheader("📁 Current Dataset")

col1, col2 = st.columns([3, 1])

with col1:
    st.write(f"**File:** {uploaded_file.name}")

with col2:
    st.success("Dataset Loaded")


# =====================================================
# NAVIGATION TABS
# =====================================================

dashboard_tab, assistant_tab, explorer_tab = st.tabs(
    [
        "📊 Dashboard",
        "🤖 AI Assistant",
        "🗂️ Data Explorer"
    ]
)


# =====================================================
# DASHBOARD
# =====================================================

with dashboard_tab:

    st.subheader("Dataset Overview")

    # KPI CARDS

    k1, k2, k3, k4 = st.columns(4)

    with k1:
        st.metric(
            "Total Records",
            f"{info['rows']:,}"
        )

    with k2:
        st.metric(
            "Total Columns",
            f"{info['columns']:,}"
        )

    with k3:
        st.metric(
            "Missing Values",
            f"{missing_count:,}"
        )

    with k4:
        st.metric(
            "Duplicate Rows",
            f"{duplicate_count:,}"
        )

    st.divider()

    # DATA QUALITY

    st.subheader("Data Quality")

    q1, q2 = st.columns([2, 1])

    with q1:

        st.write("Data completeness")

        st.progress(
            quality_percentage / 100
        )

        st.write(
            f"**{quality_percentage:.1f}%** of dataset cells "
            "contain values."
        )

    with q2:

        st.metric(
            "Completeness",
            f"{quality_percentage:.1f}%"
        )

    st.divider()

    # DATA VISUALIZATION

    st.subheader("Dataset Visualization")

    numeric_columns = df.select_dtypes(
        include="number"
    ).columns.tolist()

    categorical_columns = df.select_dtypes(
        exclude="number"
    ).columns.tolist()

    if numeric_columns and categorical_columns:

        c1, c2, c3 = st.columns(3)

        with c1:
            dashboard_chart = st.selectbox(
                "Chart Type",
                ["Bar Chart", "Line Chart"],
                key="dashboard_chart"
            )

        with c2:
            dashboard_x = st.selectbox(
                "Category",
                categorical_columns,
                key="dashboard_x"
            )

        with c3:
            dashboard_y = st.selectbox(
                "Measure",
                numeric_columns,
                key="dashboard_y"
            )

        chart_data = (
            df.groupby(dashboard_x, dropna=False)[dashboard_y]
            .sum()
            .reset_index()
        )

        chart_data[dashboard_x] = (
            chart_data[dashboard_x].astype(str)
        )

        chart_data = chart_data.head(20)

        if dashboard_chart == "Bar Chart":

            fig = create_bar_chart(
                chart_data,
                dashboard_x,
                dashboard_y
            )

        else:

            fig = create_line_chart(
                chart_data,
                dashboard_x,
                dashboard_y
            )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    else:

        st.info(
            "This dataset needs at least one numerical "
            "and one categorical column for this chart."
        )

    st.divider()

    # DATASET PREVIEW

    st.subheader("Recent Records")

    st.dataframe(
        df.head(10),
        use_container_width=True,
        hide_index=True
    )


# =====================================================
# AI ASSISTANT
# =====================================================

with assistant_tab:

    st.subheader("🤖 DataMind AI Assistant")

    st.write(
        "Ask questions about your dataset using natural language."
    )

    st.info(
        "Example: Which contract type has the highest customer churn?"
    )

    # CREATE SQLITE DATABASE

    connection = create_database(
        df,
        db_name=":memory:"
    )

    try:

        # DISPLAY CHAT HISTORY

        for message in st.session_state.messages:

            with st.chat_message(message["role"]):
                st.markdown(message["content"])

        # CHAT INPUT

        question = st.chat_input(
            "Ask a question about your dataset..."
        )

        if question:

            st.session_state.messages.append({
                "role": "user",
                "content": question
            })

            with st.chat_message("user"):
                st.markdown(question)

            with st.chat_message("assistant"):

                try:

                    # GENERATE SQL

                    with st.spinner("Qwen is generating SQL..."):

                        sql = generate_sql(
                            question,
                            df.columns.tolist()
                        )

                    cleaned_sql = sql.strip()

                    cleaned_sql = re.sub(
                        r"```(?:sql)?|```|`+",
                        "",
                        cleaned_sql,
                        flags=re.IGNORECASE
                    )

                    cleaned_sql = re.sub(
                        r"^\s*sql\s*",
                        "",
                        cleaned_sql,
                        flags=re.IGNORECASE
                    )

                    cleaned_sql = cleaned_sql.strip().rstrip(";")

                    # BASIC SQL VALIDATION

                    forbidden = re.compile(
                        r"\b(INSERT|UPDATE|DELETE|DROP|ALTER|"
                        r"CREATE|REPLACE|ATTACH|DETACH|PRAGMA|"
                        r"VACUUM|REINDEX)\b",
                        re.IGNORECASE
                    )

                    valid_sql = (
                        re.match(
                            r"^(SELECT|WITH)\b",
                            cleaned_sql,
                            re.IGNORECASE
                        )
                        and not forbidden.search(cleaned_sql)
                        and ";" not in cleaned_sql
                    )

                    if not valid_sql:

                        raise ValueError(
                            "SQL query rejected. Please rephrase "
                            "your question."
                        )

                    # EXECUTE SQL

                    with st.spinner("Analysing your data..."):

                        result = run_query(
                            connection,
                            cleaned_sql
                        )

                    # AUTOMATIC CHART GENERATION

                    st.subheader("📊 AI-Generated Visualization")

                    fig, chart_type = create_auto_chart(
                        question,
                        result
                    )

                    if fig is not None:

                        st.caption(
                            f"Automatically selected: {chart_type}"
                        )

                        st.plotly_chart(
                            fig,
                            use_container_width=True
                        )

                    else:

                        st.info(chart_type)

                    st.session_state.latest_result = result.copy()
                    st.session_state.latest_sql = cleaned_sql
                    st.session_state.latest_question = question

                    # GENERATE AI INSIGHTS

                    with st.spinner("Generating AI insights..."):

                        insights = generate_insights(
                            question,
                            result
                        )

                    st.session_state.latest_insights = insights

                    # INSIGHTS ARE DISPLAYED ONLY IN THE REPORT PANEL

                except Exception as error:

                    error_message = f"Analysis error: {error}"

                    st.error(error_message)

                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": error_message
                    })

        # =============================================
        # BUSINESS INSIGHTS REPORT PANEL
        # =============================================

        if st.session_state.latest_insights:

            st.divider()

            st.subheader("💡 AI Business Insights Report")

            with st.container(border=True):

                st.markdown("### 📋 Business Analysis Report")

                st.markdown(
                    st.session_state.latest_insights
                )

                st.divider()

                st.caption(
                    "Generated by DataMind AI using "
                    "Ollama + Qwen 2.5 Coder 3B"
                )

                st.download_button(
                    label="📥 Download Insights Report",
                    data=st.session_state.latest_insights,
                    file_name="DataMind_AI_Insights.txt",
                    mime="text/plain",
                    key="download_insights"
                )

        # =============================================
        # LATEST QUERY RESULTS
        # =============================================

        if st.session_state.latest_result is not None:

            st.divider()

            st.subheader("📋 Latest Query Results")

            st.write(
                "**Question:**",
                st.session_state.latest_question
            )

            with st.expander("View Generated SQL"):

                st.code(
                    st.session_state.latest_sql,
                    language="sql"
                )

            st.dataframe(
                st.session_state.latest_result,
                use_container_width=True,
                hide_index=True
            )

    finally:

        connection.close()


# =====================================================
# DATA EXPLORER
# =====================================================

with explorer_tab:

    st.subheader("🗂️ Data Explorer")

    st.write(
        "Explore your dataset structure, column types "
        "and data quality."
    )

    # COLUMN INFORMATION

    column_info = pd.DataFrame({
        "Column Name": df.columns,
        "Data Type": [
            str(dtype) for dtype in df.dtypes
        ],
        "Missing Values": [
            int(df[column].isnull().sum())
            for column in df.columns
        ],
        "Unique Values": [
            int(df[column].nunique())
            for column in df.columns
        ]
    })

    st.markdown("### Column Information")

    st.dataframe(
        column_info,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    # MISSING VALUE ANALYSIS

    st.markdown("### Missing Value Analysis")

    missing_data = (
        df.isnull()
        .sum()
        .reset_index()
    )

    missing_data.columns = [
        "Column",
        "Missing Values"
    ]

    missing_data = missing_data[
        missing_data["Missing Values"] > 0
    ]

    if missing_data.empty:

        st.success("No missing values found.")

    else:

        st.dataframe(
            missing_data,
            use_container_width=True,
            hide_index=True
        )

        st.bar_chart(
            missing_data.set_index("Column")
        )

    st.divider()

    # STATISTICAL SUMMARY

    st.markdown("### Statistical Summary")

    st.dataframe(
        df.describe(include="all").T,
        use_container_width=True
    )


# =====================================================
# FOOTER
# =====================================================

st.divider()

st.caption(
    "DataMind AI | Local LLM-Powered Conversational "
    "Data Analytics Platform"
)

st.caption(
    "Built with Python • Pandas • SQLite • Ollama • "
    "Qwen • Streamlit • Plotly"
)