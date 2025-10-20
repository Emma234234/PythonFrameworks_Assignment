# app.py
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Title and description
st.title("CORD-19 Research Papers Dashboard")
st.write("Explore COVID-19 research papers from the CORD-19 metadata dataset.")

# Load data
df = pd.read_csv('metadata_sample.csv')
df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
df['year'] = df['publish_time'].dt.year

# Preview
st.subheader("Dataset Preview")
st.dataframe(df.head())

# Year filter
years = sorted(df['year'].dropna().unique())
selected_year = st.selectbox("Select a Year", years)
filtered = df[df['year'] == selected_year]

st.write(f"Number of papers in {selected_year}: {len(filtered)}")

# Plot publications per year
st.subheader("Publications per Year")
fig, ax = plt.subplots()
df['year'].value_counts().sort_index().plot(kind='bar', ax=ax, color='skyblue')
st.pyplot(fig)

# Plot top journals
st.subheader("Top 10 Journals")
fig2, ax2 = plt.subplots()
df['journal'].value_counts().head(10).plot(kind='barh', ax=ax2, color='lightcoral')
st.pyplot(fig2)
