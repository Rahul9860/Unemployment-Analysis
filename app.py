import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Unemployment Analysis", layout="wide")

st.title("📊 Unemployment Analysis in India")

# Load Dataset
df = pd.read_csv("Unemployment in India.csv")

# Remove extra spaces from column names
df.columns = df.columns.str.strip()

# Remove missing values
df = df.dropna()

# Dataset Preview
st.subheader("Dataset Preview")
st.dataframe(df)

# State Selection
states = sorted(df["Region"].unique())
selected_state = st.selectbox("Select State", states)

state_data = df[df["Region"] == selected_state]

st.subheader(f"Unemployment Data for {selected_state}")
st.dataframe(state_data)

# Average Unemployment Rate
avg_rate = state_data["Estimated Unemployment Rate (%)"].mean()

st.metric(
    label="Average Unemployment Rate",
    value=f"{avg_rate:.2f}%"
)

# Graph
st.subheader("Unemployment Trend")

fig, ax = plt.subplots(figsize=(10,5))

ax.plot(
    state_data["Date"],
    state_data["Estimated Unemployment Rate (%)"],
    marker="o"
)

ax.set_xlabel("Date")
ax.set_ylabel("Unemployment Rate (%)")
ax.set_title(selected_state)

plt.xticks(rotation=45)

st.pyplot(fig)