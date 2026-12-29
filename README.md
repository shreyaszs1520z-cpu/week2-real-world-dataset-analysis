# Week 2 — Real-World Dataset Analysis Using Python

## Dataset
This project uses the classic Fisher's Iris flower measurements dataset, distributed through Scikit-learn's built-in datasets. It contains 150 measured flower observations across three Iris species and four numeric features: sepal length, sepal width, petal length and petal width (all in centimetres). The CSV is an export of this established dataset, not fabricated sample records.

## Tasks completed
1. Loaded the CSV with Pandas.
2. Inspected missing values and duplicate rows, then cleaned the data.
3. Used `groupby`, filtering and sorting to find patterns.
4. Created two Matplotlib charts.
5. Summarised the findings.

## Main findings
- Iris virginica has the highest average petal length (5.56 cm).
- Filtering for petal length greater than 5 cm returns mostly virginica observations, plus some versicolor observations.
- Petal length and sepal length show a positive association, and the scatter plot displays species clusters.

## Run in Google Colab
1. Upload `week2_iris_dataset_analysis.ipynb` and `iris_measurements.csv` to Colab.
2. Open the notebook and run all cells from top to bottom.

## Files
- `iris_measurements.csv` — dataset
- `week2_iris_dataset_analysis.ipynb` — Colab notebook
- `analysis.py` — standalone Python script
- `average_petal_length_by_species.png` — chart 1
- `sepal_vs_petal_length.png` — chart 2
