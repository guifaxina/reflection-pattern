import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("coffee_sales.csv")

print(df.head())
print(df.columns)

revenue_by_coffee = (
    df.groupby("coffee_name")["money"].sum().sort_values(ascending=False)
)

revenue_by_coffee.plot(kind="bar")

plt.title("Total revenue by Coffee Type")
plt.ylabel("Total revenue")
plt.xlabel("Coffee type")
plt.tight_layout()
plt.savefig("chart_manual.png", dpi=300)
plt.close()

print("Saved chart_manual.png")
