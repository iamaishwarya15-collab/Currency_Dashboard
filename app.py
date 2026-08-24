#Dhanushree H C 4GW25CS027
#RANJINI N M 4GW25CS079
#AISHWARYA 4GW25CS003

import pandas as pd
import matplotlib.pyplot as plt

# Read the cleaned file
df = pd.read_csv("cleaned_merged_file.csv")

# Convert columns
df["date"] = pd.to_datetime(df["date"])
df["close"] = pd.to_numeric(df["close"], errors="coerce")

# Select the 4 currency pairs
pairs = ["USDARS", "USDBRL", "USDCLP", "USDMXN"]

# Keep only required pairs
df = df[df["pair"].isin(pairs)]

# Sort by date
df = df.sort_values("date")

# Plot trend lines
plt.figure(figsize=(12, 6))

for pair in pairs:
    data = df[df["pair"] == pair]
    plt.plot(data["date"], data["close"], label=pair)

plt.title("Currency Value Trend – 4 Currency Pairs")
plt.xlabel("Date")
plt.ylabel("Closing Value")
plt.legend()
plt.grid(True)
plt.xticks(rotation=45)

plt.tight_layout()
plt.show()
