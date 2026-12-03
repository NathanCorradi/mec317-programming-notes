import matplotlib.pyplot as plt
x_values = range(1,1001)
y_vlaues = [x**2 for x in x_values]

plt.style.use('fivethirtyeight')
fig, ax = plt.subplots()
ax.scatter(x_values, y_vlaues,c='green', s=10)

ax.set_title("Increasing numbers", fontsize=24)
ax.set_xlabel("Value", fontsize =14)
ax.set_ylabel("Increase in Value", fontsize=14)

#Set the range for each axis
ax.axis([0,1100,0,1100000])
plt.savefig('squares_plot.png', bbox_inches='tight')

plt.show()