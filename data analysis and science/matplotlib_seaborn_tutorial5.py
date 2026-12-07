import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns

x = np.linspace(-18, 20, 50)
e = 2.71
y_linear = 2 * x + 3
y_quad = x ** 2 - 4 * x + e*x

sns.set_theme(style="darkgrid")
fig, axes = plt.subplots(1, 2, figsize=(10, 4))

axes[0].plot(x, y_linear, color="royalblue")
axes[0].set_title("Linear Growth")
axes[0].set_xlabel("x; (T): y = 2x + 3")
axes[0].set_ylabel("y")

axes[1].plot(x, y_quad, color="seagreen")
axes[1].set_title("Quadratic Growth")
axes[1].set_xlabel("x; f(x) = x^2 - 4x + ex")
axes[1].set_ylabel("y")

plt.tight_layout()
plt.show()