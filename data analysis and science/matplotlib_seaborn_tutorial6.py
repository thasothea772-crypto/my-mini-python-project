import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

x = np.linspace(1, 10, 50)
e = 2.71
y_quad = 2 * x ** 2 - 2 * x + np.log(x) - e
y_linear = 2 * x - 5

sns.set_theme(style="darkgrid")
fig, axes = plt.subplots(1, 1, figsize=(6, 4))

axes.plot(x, y_quad, color="royalblue", label="Quadratic" )
axes.plot(x, y_linear, color="seagreen", label="Linear")

axes.set_title("Function f(x) = 2x² - 2x + ln(x) - e")
axes.set_xlabel("x, (T): y = 2x - 5")
axes.set_ylabel("y")
axes.legend()

plt.tight_layout()
plt.show()