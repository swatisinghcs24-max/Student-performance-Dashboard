import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Student Performance Dashboard",
    layout="wide"
)

st.title("📊 Student Performance Dashboard")

# Read CSV file
df = pd.read_csv("students.csv")

# Show Data
st.header("Student Data")

st.dataframe(df)

# Calculate Average
df["Average"] = (
    df["Math"] +
    df["Science"] +
    df["English"]
)/3

# Show Average Table
st.header("Average Marks")

st.dataframe(df)

# Bar Chart
st.header("Bar Chart")

fig = px.bar(
    df,
    x="Name",
    y="Average",
    color="Average",
    text="Average"
)

st.plotly_chart(fig)

# Pie Chart
st.header("Pie Chart")

fig2 = px.pie(
    df,
    values="Average",
    names="Name"
)

st.plotly_chart(fig2)

# Line Chart
st.header("Math Marks")

fig3 = px.line(
    df,
    x="Name",
    y="Math",
    markers=True
)

st.plotly_chart(fig3)

# Top Performer
highest = df.loc[df["Average"].idxmax()]

st.success(
    f"Top Performer : {highest['Name']} ({highest['Average']:.2f} Marks)"
)

# Subject Average
st.header("Subject Average")

subject_avg = pd.DataFrame({
    "Subject": ["Math", "Science", "English"],
    "Average": [
        df["Math"].mean(),
        df["Science"].mean(),
        df["English"].mean()
    ]
})

fig4 = px.bar(
    subject_avg,
    x="Subject",
    y="Average",
    color="Average",
    text="Average"
)

st.plotly_chart(fig4)