
import pandas as pd
import streamlit as st

# Page Configuration
st.set_page_config(
    page_title="AI Analytics Dashboard",
    page_icon="🤖",
    layout="wide"
)

# Load Data
df = pd.read_csv(
    "AI_Usage_and_Impact_on_Students_and_Professionals.csv"
)

# Convert Numeric Columns
numeric_columns = [
    "AI_Usage_Hours_Per_Day",
    "Productivity_Score",
    "Satisfaction_Score",
    "Time_Saved_Hours_Per_Week"
]

for col in numeric_columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# Dashboard Title
st.title("🤖 AI Analytics Dashboard")
st.caption("AI Usage and Impact Analysis")

# Sidebar
st.sidebar.title("Dashboard Menu")

user_types = ["All"] + sorted(df["User_Type"].dropna().unique())

selected_user = st.sidebar.selectbox(
    "Select User Type",
    user_types
)

tools = ["All"] + sorted(df["AI_Tool"].dropna().unique())

selected_tool = st.sidebar.selectbox(
    "Select AI Tool",
    tools
)

# Filters
filtered_df = df.copy()

if selected_user != "All":
    filtered_df = filtered_df[
        filtered_df["User_Type"] == selected_user
    ]

if selected_tool != "All":
    filtered_df = filtered_df[
        filtered_df["AI_Tool"] == selected_tool
    ]

# KPI Cards
st.subheader("Dashboard Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Users", len(filtered_df))

col2.metric(
    "Average AI Usage",
    f"{filtered_df['AI_Usage_Hours_Per_Day'].mean():.2f} Hours"
)

col3.metric(
    "Productivity Score",
    f"{filtered_df['Productivity_Score'].mean():.2f}"
)

col4.metric(
    "Satisfaction Score",
    f"{filtered_df['Satisfaction_Score'].mean():.2f}"
)

st.divider()

# AI Tools Analysis
st.subheader("📊 AI Tools Analysis")

col1, col2 = st.columns(2)

with col1:
    st.write("Most Popular AI Tools")

    tool_counts = filtered_df["AI_Tool"].value_counts()

    st.bar_chart(tool_counts)

with col2:
    st.write("User Type Analysis")

    user_counts = filtered_df["User_Type"].value_counts()

    st.bar_chart(user_counts)

# Productivity Analysis
st.divider()

st.subheader("📈 Productivity Analysis")

col1, col2 = st.columns(2)

with col1:
    st.write("AI Usage Hours")

    usage_data = filtered_df[
        "AI_Usage_Hours_Per_Day"
    ].dropna()

    st.line_chart(usage_data)

with col2:
    st.write("Weekly Time Saved")

    time_data = filtered_df[
        "Time_Saved_Hours_Per_Week"
    ].dropna()

    st.area_chart(time_data)

# Satisfaction Analysis
st.divider()

st.subheader("⭐ Satisfaction Analysis")

satisfaction = filtered_df["Satisfaction_Score"].value_counts().sort_index()

st.bar_chart(satisfaction)

# Recommendation Analysis
st.subheader("👍 AI Recommendation Analysis")

recommendation = filtered_df["Would_Recommend"].value_counts()

st.bar_chart(recommendation)

# Data Search
st.divider()

st.subheader("🔍 Search Dataset")

search = st.text_input("Search any keyword")

if search:
    search_df = filtered_df[
        filtered_df.astype(str).apply(
            lambda row: row.str.contains(
                search, case=False, na=False
            ).any(),
            axis=1
        )
    ]
else:
    search_df = filtered_df

st.dataframe(search_df, use_container_width=True)

# Download
st.download_button(
    "📥 Download Filtered Dataset",
    data=search_df.to_csv(index=False),
    file_name="AI_Analytics_Data.csv",
    mime="text/csv"
)

# Footer
st.divider()
st.caption("AI Analytics Dashboard | Built with Python, Pandas & Streamlit")
