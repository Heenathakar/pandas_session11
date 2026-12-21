
2.
<p>Create a dual-axis chart with `twinx()`: the left axis shows daily total fare as a solid line (`linewidth=2`, `marker='o'`), the right axis shows daily trip count as a dashed line (`linestyle='--'`, `marker='s'`), with coloured axis labels and one combined legend. Save it as 'fare_vs_trips_dual.png'. Hint: Join the handles from `get_legend_handles_labels()` of both axes.</p>

import matplotlib.pyplot as plt

# 1. Calculate daily total fare and daily trip count
daily_fare = df['fare_inr'].resample('D').sum()
daily_trips = df['trip_id'].resample('D').count()

# 2. Create figure and left axis
fig, ax1 = plt.subplots(figsize=(10, 5))

# 3. Plot daily total fare on left axis
line1 = ax1.plot(
    daily_fare.index,
    daily_fare.values,
    color='blue',
    linewidth=2,
    marker='o',
    label='Daily Total Fare'
)

ax1.set_xlabel('Date')
ax1.set_ylabel('Total Fare (INR)', color='blue')
ax1.tick_params(axis='y', labelcolor='blue')

# 4. Create right axis using twinx()
ax2 = ax1.twinx()

# 5. Plot daily trip count on right axis
line2 = ax2.plot(
    daily_trips.index,
    daily_trips.values,
    color='orange',
    linestyle='--',
    marker='s',
    label='Daily Trip Count'
)

ax2.set_ylabel('Number of Trips', color='orange')
ax2.tick_params(axis='y', labelcolor='orange')

# 6. Add title
ax1.set_title('Daily Total Fare vs Daily Trip Count')

# 7. Combine legends from both axes
lines = line1 + line2
labels = [line.get_label() for line in lines]

ax1.legend(lines, labels, loc='upper left')

# 8. Save and display
plt.tight_layout()
plt.savefig('fare_vs_trips_dual.png')
plt.show()

print("Dual-axis chart saved successfully!")
