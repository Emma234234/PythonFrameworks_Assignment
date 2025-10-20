# analysis.py
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset (sample)
df = pd.read_csv('metadata_sample.csv')

# Basic exploration
print("Shape of data:", df.shape)
print("\nColumn info:")
print(df.info())
print("\nMissing values:")
print(df.isnull().sum())

# Handle missing values
df = df.dropna(subset=['title', 'abstract'])
df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
df['year'] = df['publish_time'].dt.year

# Visualization 1: Papers per year
plt.figure(figsize=(8,5))
df['year'].value_counts().sort_index().plot(kind='bar', color='skyblue')
plt.title("Publications per Year")
plt.xlabel("Year")
plt.ylabel("Number of Papers")
plt.tight_layout()
plt.show()

# Visualization 2: Top 10 Journals
plt.figure(figsize=(8,5))
df['journal'].value_counts().head(10).plot(kind='barh', color='lightcoral')
plt.title("Top 10 Journals Publishing COVID-19 Papers")
plt.xlabel("Number of Papers")
plt.ylabel("Journal")
plt.tight_layout()
plt.show()
