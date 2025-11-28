# import matplotlib.pyplot as plt

# days = [1, 2, 3, 4, 5]
# temp = [30, 32, 33, 31, 29]

# plt.plot(days, temp, marker='o')
# plt.xlabel("Day")
# plt.ylabel("Temperature (°C)")
# plt.title("Temperature Change Over 5 Days")
# plt.grid(True)
# plt.show()

# import matplotlib.pyplot as plt

# products = ["A", "B", "C", "D"]
# sales = [100, 250, 180, 90]

# plt.bar(products, sales)
# plt.xlabel("Products")
# plt.ylabel("Sales")
# plt.title("Sales Comparison")
# plt.show()

# Scatter Plot
# import matplotlib.pyplot as plt

# height = [140, 150, 160, 170, 180]
# weight = [40, 45, 50, 65, 75]

# plt.scatter(height, weight)
# plt.xlabel("Height (cm)")
# plt.ylabel("Weight (kg)")
# plt.title("Height vs Weight")
# plt.show()

# Pie Chart
# import matplotlib.pyplot as plt

# companies = ["A", "B", "C", "D"]
# market_share = [40, 25, 20, 15]

# plt.pie(market_share, labels=companies, autopct='%1.1f%%')
# plt.title("Market Share Distribution")
# plt.show()

# Histogram
import matplotlib.pyplot as plt
ages = [22, 25, 25, 30, 32, 35, 40, 41, 42, 43, 45, 48, 50]

plt.hist(ages, bins=5)
plt.xlabel("Age")
plt.ylabel("Frequency")
plt.title("Age Distribution")
plt.show()


# The end (part 2)