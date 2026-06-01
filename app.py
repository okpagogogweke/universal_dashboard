import pandas as pd
import streamlit as st
import plotly.express as px

from streamlit_autorefresh import st_autorefresh
st_autorefresh(interval=60000)  # refresh every 60 seconds


uploaded_file = st.file_uploader("Upload your dataset", type=["csv", "xlsx"])

if uploaded_file is not None:
    if uploaded_file.name.endswith(".csv"):
        df = pd.read_csv(uploaded_file)
    else:
        df = pd.read_excel(uploaded_file)




# ---- LOAD DATA ----
df = pd.read_excel("kinexon_small.xlsx")

# ---- PLAYER FILTER (must come BEFORE using filtered_df) ----
st.subheader("Filter Players")

player_list = df[df.columns[0]].unique()

selected_players = st.multiselect(
    "Choose players to display:",
    player_list,
    default=player_list
)

filtered_df = df[df[df.columns[0]].isin(selected_players)]

# ---- SHOW FILTERED DATA ----
st.subheader("Raw Data Preview")
st.dataframe(filtered_df)

# ---- UNIVERSAL BAR CHART ----
numeric_cols = filtered_df.select_dtypes(include=['int64', 'float64']).columns

fig = px.bar(
    filtered_df,
    x=filtered_df.columns[0],
    y=numeric_cols[0],
    title=f"Bar Chart of {numeric_cols[0]}"
)
st.plotly_chart(fig)

# ---- DROPDOWN METRIC CHART ----
st.subheader("Choose a Metric to Visualize")

selected_metric = st.selectbox(
    "Select a numeric column:",
    numeric_cols
)

fig2 = px.bar(
    filtered_df,
    x=filtered_df.columns[0],
    y=selected_metric,
    title=f"{selected_metric} by {filtered_df.columns[0]}"
)
st.plotly_chart(fig2)

# ---- SCATTER PLOT ----
st.subheader("Universal Scatter Plot")

if len(numeric_cols) >= 2:
    fig3 = px.scatter(
        filtered_df,
        x=numeric_cols[0],
        y=numeric_cols[1],
        hover_name=filtered_df.columns[0],
        title=f"{numeric_cols[0]} vs {numeric_cols[1]}"
    )
    st.plotly_chart(fig3)
else:
    st.write("Not enough numeric columns for a scatter plot.")
