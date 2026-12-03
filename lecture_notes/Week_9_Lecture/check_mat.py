import matplotlib.pyplot as plt
input_values = [1,2,3,4,5]
increase = [1,4,9,16,25] 
plt.style.use('fivethirtyeight')
fig, ax = plt.subplots() 
ax.plot(input_values, increase, linewidth=3)

#set the chart title and lable the axis of the diagram
ax.set_title("Increasing numbers", fontsize=14)
ax.set_xlabel("Value", fontsize=24)
ax.set_ylabel("Increase in value", fontsize=14)

#Set the size of the tick labels
ax.tick_params(axis='both', labelsize=14)
plt.show()