3.
<p>Plot the fare distribution of each area as box plots in one axes with `ax.boxplot`, using five lists built with a list comprehension and `df.loc`, and label the x ticks with the area names. Save it as 'fare_by_area_box.png'. Hint: Call `ax.set_xticklabels(areas)` after drawing. Constraint: Do not use `groupby` or Seaborn.</p>


import matplotlib.pyplot as plt

# 1. List of area names
areas = ['Navrangpura', 'Maninagar', 'Satellite', 'Vastrapur', 'Paldi']

# 2. Build five lists using list comprehension and df.loc
fare_data = [
    df.loc[df['area'] == area, 'fare_inr'].tolist()
    for area in areas
]

# 3. Create one axes
fig, ax = plt.subplots(figsize=(8, 5))

# 4. Draw box plots
ax.boxplot(fare_data)

# 5. Set area names on x-axis
ax.set_xticklabels(areas)

# 6. Add title and labels
ax.set_title('Fare Distribution by Area')
ax.set_xlabel('Area')
ax.set_ylabel('Fare (INR)')

# 7. Save and display
plt.tight_layout()
plt.savefig('fare_by_area_box.png')
plt.show()

print("Box plot saved successfully!")
