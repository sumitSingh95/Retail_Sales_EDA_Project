# Retail Sales — EDA Project

A simple, self-contained Exploratory Data Analysis project on retail sales data.

## Contents
- `retail_sales_data.csv` — the dataset (5,000 order line-items: dates, customer
  demographics, products, categories, prices, discounts, region, payment method).
- `Retail_Sales_EDA.ipynb` — the main notebook. Already executed, so you can open
  it and see all charts immediately, or re-run it yourself (Kernel → Restart & Run All).
- `generate_data.py` — the script used to generate the dataset (kept for
  transparency / in case you want to regenerate or tweak it).

## How to run
1. Install requirements: `pip install pandas numpy matplotlib seaborn jupyter`
2. Open a terminal in this folder and run: `jupyter notebook Retail_Sales_EDA.ipynb`
3. Run all cells (Kernel → Restart & Run All).

## What the notebook covers
- Data loading & inspection (shape, dtypes, nulls)
- Descriptive statistics (mean, median, mode, std)
- Monthly & quarterly sales trend charts
- Customer demographics (age groups, gender)
- Product analysis: top 10 products, revenue by category
- Correlation heatmap
- Bonus insight: payment method by region + weekday order value
- Markdown observations after every chart
- A conclusion with 5 actionable business recommendations

## Note on the dataset
This is a **synthetic dataset** built to mimic real retail sales patterns (seasonal
spikes around holidays, realistic product mix, age/gender distribution, discounts,
etc.), so you can practice the full EDA workflow end-to-end without needing to
download anything from Kaggle. If you'd prefer to use a real dataset instead, any of
these work with this same notebook with only minor column-name tweaks:
- Kaggle: "Superstore Sales Dataset"
- Kaggle: "Retail Sales Data"
- Kaggle: "E-Commerce Sales Dataset"
