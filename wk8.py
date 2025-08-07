# 📦 Load Libraries
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Optional: to make it look nicer
sns.set(style="whitegrid")
plt.rcParams["figure.figsize"] = (10, 6)

# ========================================
# Task 1: Load & Explore the Dataset
# ========================================

# Try loading CSV with error handling
try:
    df = pd.read_csv("covid_data.csv", parse_dates=["date"])
    print("✅ Data loaded successfully.\n")
except FileNotFoundError:
    print("❌ The CSV file was not found. Please check the path.")

# Display first few rows
print("📌 Preview:")
print(df.head())

# Data types and nulls
print("\n📊 Data Types:")
print(df.dtypes)

print("\n🕳️ Missing Values:")
print(df.isnull().sum())

# Clean data (fill missing with 0)
df.fillna(0, inplace=True)

# ========================================
# Task 2: Basic Data Analysis
# ========================================

# Global total cases & deaths
global_totals = df.groupby("date")[["new_cases", "new_deaths"]].sum()

print("\n📈 Summary Statistics:")
print(global_totals.describe())

# Top 5 countries with most cases on the last date
latest_date = df["date"].max()
latest = df[df["date"] == latest_date]
top_countries = latest.sort_values(by="total_cases", ascending=False).head(5)

print(f"\n🌍 Top 5 Countries by Total Cases on {latest_date.date()}:")
print(top_countries[["country", "total_cases", "total_deaths"]])

# ========================================
# Task 3: Data Visualization
# ========================================

# 1. Line chart of new global cases over time
plt.plot(global_totals.index, global_totals["new_cases"], label="New Cases")
plt.title("Global New COVID-19 Cases Over Time")
plt.xlabel("Date")
plt.ylabel("New Cases")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()

# 2. Bar chart: Total cases for top 5 countries
sns.barplot(data=top_countries, x="country", y="total_cases", palette="viridis")
plt.title("Top 5 Countries by Total COVID-19 Cases")
plt.ylabel("Total Cases")
plt.xlabel("Country")
plt.tight_layout()
plt.show()

# 3. Histogram: Distribution of total deaths
plt.hist(df["total_deaths"], bins=30, color='crimson')
plt.title("Distribution of Total Deaths Across Countries")
plt.xlabel("Total Deaths")
plt.ylabel("Frequency")
plt.tight_layout()
plt.show()

# 4. Scatter plot: Total Cases vs Total Deaths
sns.scatterplot(data=latest, x="total_cases", y="total_deaths", hue="country")
plt.title("Total Cases vs. Total Deaths by Country")
plt.xlabel("Total Cases")
plt.ylabel("Total Deaths")
plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
plt.tight_layout()
plt.show()
