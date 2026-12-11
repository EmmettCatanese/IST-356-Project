from combine import comb_years
import matplotlib.pyplot as plt

df = comb_years("Fair Purchase Price", "Toyota", "Camry")

ax = df.plot(marker="o", colormap="tab20", figsize=(12, 6))
ax.legend(bbox_to_anchor=(1.02, 1), loc="upper left")
plt.xlabel("Year")
plt.ylabel("Fair Purchase Price ($)")
plt.tight_layout()
plt.show()
