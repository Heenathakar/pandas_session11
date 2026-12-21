4.
<p>Draw the daily total fare line again, mark the highest-fare day with `ax.annotate` and an arrow, write its fare with `ax.text`, and add the average daily total as a dashed `ax.axhline`. Assert the annotated date equals the `idxmax()` of the daily series and save 'fare_peak_annotated.png'. Run Restart & Run All and push to 's11_auto_subplots' in your GitHub repo 'ds_analysis_portfolio'.</p>


import pandas as pd
import matplotlib.pyplot as plt

# 1. Calculate daily total fare
daily_fare = df['fare_inr'].resample('D').sum()

# 2. Find the highest-fare day
peak_date = daily_fare.idxmax()
peak_fare = daily_fare.max()

# 3. Calculate average daily fare
average_fare = daily_fare.mean()

# 4. Create line chart
fig, ax = plt.subplots(figsize=(10, 5))

ax.plot(
    daily_fare.index,
    daily_fare.values,
    marker='o',
    label='Daily Total Fare'
)

# 5. Mark the highest-fare day with annotation and arrow
ax.annotate(
    'Highest Fare Day',
    xy=(peak_date, peak_fare),
    xytext=(peak_date, peak_fare + 500),
    arrowprops=dict(arrowstyle='->', color='red'),
    color='red'
)

# 6. Write peak fare on chart
ax.text(
    peak_date,
    peak_fare,
    f'Fare: ₹{peak_fare:.0f}',
    fontsize=9
)

# 7. Add average daily fare line
ax.axhline(
    average_fare,
    color='green',
    linestyle='--',
    label=f'Average Daily Fare: ₹{average_fare:.2f}'
)

# 8. Add title and labels
ax.set_title('Daily Total Fare with Highest-Fare Day')
ax.set_xlabel('Date')
ax.set_ylabel('Total Fare (INR)')
ax.legend()

plt.tight_layout()

# 9. Assert peak date is correct
assert peak_date == daily_fare.idxmax()

# 10. Save chart
plt.savefig('fare_peak_annotated.png')
plt.show()

print("Highest fare date:", peak_date)
print("Highest daily fare:", peak_fare)
print("Average daily fare:", average_fare)
print("Assertion passed!")
