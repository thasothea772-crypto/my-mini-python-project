import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns

x = np.linspace(1, 10, 50)
e = 2.71
y_quad = 2*x**2 - np.log(x**2) + np.log(e**x) + e**(2*x)
y_linear = 4*x - 2

sns.set_theme(style="darkgrid")
fig, axes = plt.subplots(1, 1, figsize=(6, 4))

axes.plot(x, y_quad, color="royalblue", label="Quadratic")
axes.plot(x, y_linear, color="seagreen", label="Linear")

axes.set_title("Function of f(x) = 2x² - ln(x²) + ln(e^x) + e^(2x)")
axes.set_xlabel("x, (T): y = 4x -2")
axes.set_ylabel("y")
axes.legend()

plt.tight_layout()
plt.show()