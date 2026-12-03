import matplotlib.pyplot as plt
x_values = [1,2,3,4,5]
y_values = [1,4,9,16,25]
plt.style.use('seaborn-v0_8')
fig, ax = plt.subplots()
ax.scatter(x_values, y_values, s=200)

#set chart title and label on axis
ax.set_title("Incresase numbers", fontsize=24)
ax.set_xlabel("Value", fontsize = 14)
ax.set_ylabel("Squear of Value", fontsize=14)

#set size of tick lables
ax.tick_params(axis='both',which ='major', labelsize=14)

plt.show()