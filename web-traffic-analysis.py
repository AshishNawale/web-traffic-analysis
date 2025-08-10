import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset (adjust path if needed)
df = pd.read_csv('traffic.csv')

# Print columns for reference
print(df.columns)

# Rename columns for consistency
df.rename(columns={"Date": "date", "Visits": "visits"}, inplace=True)

# Convert 'date' column to datetime
df['date'] = pd.to_datetime(df['date'], errors='coerce')
df.dropna(subset=['date'], inplace=True)

# Basic stats
total_visits = df['visits'].sum()
avg_visits = df['visits'].mean()
max_visits_day = df.loc[df['visits'].idxmax(), 'date']
min_visits_day = df.loc[df['visits'].idxmin(), 'date']

print(f"Total Visits: {total_visits}")
print(f"Avg Visits per Day: {avg_visits:.2f}")
print(f"Max Visits Day: {max_visits_day}")
print(f"Min Visits Day: {min_visits_day}")

# Group by date and plot visits over time
plt.figure(figsize=(12,5))
df.groupby('date')['visits'].sum().plot()
plt.title('Website Visits Over Time')
plt.xlabel('Date')
plt.ylabel('Visits')
plt.tight_layout()
plt.show()

# Add day of week column
df['day_of_week'] = df['date'].dt.day_name()

# Aggregate visits by day of week in correct order
visits_weekday = df.groupby('day_of_week')['visits'].sum().reindex([
    'Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday'
])

# Plot visits by day of the week
plt.figure(figsize=(8,4))
sns.barplot(x=visits_weekday.index, y=visits_weekday.values)
plt.title('Visits by Day of the Week')
plt.xlabel('Day')
plt.ylabel('Visits')
plt.tight_layout()
plt.show()

# The dataset does not include hourly data, so we skip that part
print("No hourly data available in this dataset.")

# Print visits by day of week summary
print("\nVisits by Day of the Week:\n", visits_weekday)
