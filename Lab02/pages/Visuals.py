# This creates the page for displaying data visualizations.
# It should read data from both 'data.csv' and 'data.json' to create graphs.

import streamlit as st
import pandas as pd
import json  # The 'json' module is needed to work with JSON files.
import os    # The 'os' module helps with file system operations.
import altair as alt

# PAGE CONFIGURATION
st.set_page_config(
    page_title="Visualizations",
    page_icon="📈",
)

# PAGE TITLE AND INFORMATION
st.title("Data Visualizations 📈")
st.write("This page displays graphs based on the collected data.")

# DATA LOADING
st.divider()
st.header("Load Data")

# Load CSV
if os.path.exists("data.csv") and os.path.getsize("data.csv") > 0:
    csv_data = pd.read_csv("data.csv")
    st.success("✅ CSV data loaded successfully!")
else:
    csv_data = pd.DataFrame(columns=["Category", "Value"])
    st.warning("⚠️ CSV file missing or empty.")

# Load JSON
if os.path.exists("data.json") and os.path.getsize("data.json") > 0:
    with open("data.json") as f:
        json_data = json.load(f)
    st.success("✅ JSON data loaded successfully!")
else:
    json_data = {"chart_title": "JSON Chart", "data_points": []}
    st.warning("⚠️ JSON file missing or empty.")

# Convert JSON to DataFrame
json_df = pd.DataFrame(json_data.get("data_points", []))

# GRAPH CREATION
st.divider()
st.header("Graphs")

# --- GRAPH 1: STATIC GRAPH ---
st.subheader("Graph 1: Static — CSV Data Overview")
st.write("This static bar chart shows category values from the CSV file.")

if not csv_data.empty:
    st.bar_chart(csv_data.set_index("Category")["Value"])
else:
    st.info("No CSV data to display for this graph.")

# --- GRAPH 2: DYNAMIC GRAPH ---
st.subheader("Graph 2: Dynamic — Adjustable Line Chart")
st.write("Use the slider to select how many data rows to display. #NEW")

if not csv_data.empty:
    num_rows = st.slider("Number of rows to show", 1, len(csv_data), min(5, len(csv_data)))  # NEW
    subset_csv = csv_data.head(num_rows)

    line_chart = alt.Chart(subset_csv).mark_line(point=True).encode(
        x="Category",
        y="Value"
    )
    st.altair_chart(line_chart, use_container_width=True)  # NEW
else:
    st.info("No CSV data available for the dynamic chart.")

# --- GRAPH 3: DYNAMIC GRAPH (JSON Data) ---
st.subheader("Graph 3: Dynamic — JSON Data Chart")
st.write("You can edit the chart title below to update the graph dynamically. #NEW")

# Use Streamlit session state to store title
if "chart_title" not in st.session_state:
    st.session_state.chart_title = json_data.get("chart_title", "JSON Chart")

new_title = st.text_input("Chart Title:", st.session_state.chart_title)  # NEW
st.session_state.chart_title = new_title

if not json_df.empty:
    json_chart = alt.Chart(json_df).mark_bar().encode(
        x="label",
        y="value"
    ).properties(title=st.session_state.chart_title)
    st.altair_chart(json_chart, use_container_width=True)
else:
    st.info("No JSON data available for this graph.")


