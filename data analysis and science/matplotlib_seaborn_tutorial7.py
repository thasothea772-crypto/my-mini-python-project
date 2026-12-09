import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns

x = np.linspace(0, 10, 100)
y_linear = x - 4.266
y_quad = 2 * (x - np.log(x) - 2) - (1 + np.log(x)) / x

sns.set_theme(style="darkgrid")
fig, axes = plt.subplots(1, 1, figsize=(6, 4))

axes.plot(x, y_quad, color="royalblue", label="Quadratic")
axes.plot(x, y_linear, color="seagreen", label="Linear")

axes.set_title("Function f(x) = 2(x - ln(x) - x) - (1 + ln(x))/x")
axes.set_xlabel("x, (T): y = x - 4.266")
axes.set_ylabel("y")
axes.legend()

plt.tight_layout()
plt.show()