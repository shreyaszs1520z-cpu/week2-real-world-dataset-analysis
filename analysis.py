import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("iris_measurements.csv")
print("Missing values before cleaning:\n", df.isna().sum())
print("Duplicate rows before cleaning:", df.duplicated().sum())
df = df.drop_duplicates().dropna().copy()

numeric_cols = ["sepal_length_cm", "sepal_width_cm", "petal_length_cm", "petal_width_cm"]
species_summary = df.groupby("species")[numeric_cols].mean().round(2)
print("\nAverage measurements by species:\n", species_summary)

long_petals = df[df["petal_length_cm"] > 5]
print("\nFlowers with petal length > 5 cm:", len(long_petals))
print("\nFive largest petal lengths:\n", df.sort_values("petal_length_cm", ascending=False).head())

species_summary["petal_length_cm"].sort_values(ascending=False).plot(
    kind="bar", figsize=(8, 5), title="Average Petal Length by Iris Species"
)
plt.xlabel("Species")
plt.ylabel("Average petal length (cm)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()

for species in df["species"].unique():
    subset = df[df["species"] == species]
    plt.scatter(subset["sepal_length_cm"], subset["petal_length_cm"], label=species)
plt.title("Sepal Length vs Petal Length")
plt.xlabel("Sepal length (cm)")
plt.ylabel("Petal length (cm)")
plt.legend(title="Species")
plt.tight_layout()
plt.show()
