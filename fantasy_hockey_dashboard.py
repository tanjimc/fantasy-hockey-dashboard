import pandas as pd
import numpy as np
import streamlit as st

# Load data
df = pd.read_csv("Players.txt")

# Clean Pre-Season column (remove commas, convert to numeric)
df["Pre-Season"] = pd.to_numeric(df["Pre-Season"].astype(str).str.replace(",", ""), errors="coerce")

# Calculate draft round (divide by 14 and round up)
df["Draft Round"] = np.ceil(df["Pre-Season"] / 14).astype("Int64")

# Sidebar filter for Owner
owners = df["Owner"].unique()
selected_owner = st.sidebar.selectbox("Select Owner", sorted(owners))

# Filter dataframe for selected owner
owner_df = df[df["Owner"] == selected_owner]

# Dashboard title
st.title("🏒 Fantasy Hockey Dashboard")
st.subheader(f"Team: {selected_owner}")

# Show table with draft round and key stats
st.dataframe(owner_df[["Player", "Draft Round", "Fan Pts", "Pre-Season", "Current"]])

# Sorting option
sort_option = st.selectbox("Sort by", ["Draft Round", "Fan Pts", "Pre-Season", "Current"])
st.dataframe(owner_df.sort_values(by=sort_option))
