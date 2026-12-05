import matplotlib.pyplot as plt
import seaborn as sns

month = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
print("====== Annual Data Report ======")
a = float(input("Enter the sales data for January   : $"))
b = float(input("Enter the sales data for February  : $"))
c = float(input("Enter the sales data for March     : $"))
d = float(input("Enter the sales data for April     : $"))
e = float(input("Enter the sales data for May       : $"))
f = float(input("Enter the sales data for June      : $"))
g = float(input("Enter the sales data for July      : $"))
h = float(input("Enter the sales data for August    : $"))
i = float(input("Enter the sales data for September : $"))
j = float(input("Enter the sales data for October   : $"))
k = float(input("Enter the sales data for November  : $"))
l = float(input("Enter the sales data for December  : $"))
annual_data = [a, b, c, d, e, f, g, h, i, j, k, l]

sns.set_theme(style="darkgrid")

plt.title("Annual Data Report", fontsize=14, fontweight="bold")
plt.xlabel("Month", fontsize=12)
plt.ylabel("Annual Data", fontsize=12)

plt.bar(month, annual_data, color="skyblue", edgecolor="black")
plt.plot(month, annual_data, color="red", marker="o", linewidth=2, markersize=6)
plt.xticks(rotation=45)
plt.tight_layout()

plt.show()