1.
<p>Open a new notebook 'auto_subplots.ipynb', load 'auto_trips.csv' with `parse_dates=['trip_date']`, and build a 2x2 grid with `plt.subplots(2, 2, figsize=(12, 8))` showing daily total fare, distance vs fare, trips per area and a fare histogram, each with its own title. Call `tight_layout()` and save 'trip_grid.png'. Hint: Missed Session 10? Generate 600 trips with fare = 30 + 14 x distance plus noise and save 'auto_trips.csv' first.</p>



import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# 1. Load auto trips CSV
df = pd.read_csv('auto_trips.csv', parse_dates=['trip_date'])

# 2. Create 2x2 subplot grid
fig, ax = plt.subplots(2, 2, figsize=(12, 8))

# 3. Daily total fare
daily_fare = df.set_index('trip_date')['fare_inr'].resample('D').sum()

ax[0, 0].plot(daily_fare.index, daily_fare.values, marker='o')
ax[0, 0].set_title('Daily Total Fare')
ax[0, 0].set_xlabel('Date')
ax[0, 0].set_ylabel('Total Fare (INR)')

# 4. Distance vs Fare scatter plot
ax[0, 1].scatter(
    df['distance_km'],
    df['fare_inr'],
    color='teal',
    alpha=0.6
)
ax[0, 1].set_title('Distance vs Fare')
ax[0, 1].set_xlabel('Distance (km)')
ax[0, 1].set_ylabel('Fare (INR)')

# 5. Trips per area bar chart
area_counts = df['area'].value_counts().sort_values(ascending=False)

ax[1, 0].bar(
    area_counts.index,
    area_counts.values,
    color=['orange', 'teal', 'skyblue', 'purple', 'green']
)
ax[1, 0].set_title('Trips per Area')
ax[1, 0].set_xlabel('Area')
ax[1, 0].set_ylabel('Number of Trips')

# 6. Fare histogram
ax[1, 1].hist(df['fare_inr'], bins=15, color='orange', edgecolor='black')
ax[1, 1].set_title('Fare Distribution')
ax[1, 1].set_xlabel('Fare (INR)')
ax[1, 1].set_ylabel('Frequency')

# 7. Adjust layout
plt.tight_layout()

# 8. Save and display
plt.savefig('trip_grid.png')
plt.show()

print("Trip grid saved successfully!")
