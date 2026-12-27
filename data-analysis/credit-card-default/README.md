# Credit Card Default Prediction & Exploratory Analysis (COM2502)

Coursework project for **COM2502 Introduction to Data Science** (Group 9, Ankara University) analyzing the **UCI Default of Credit Card Clients** dataset (`30,000` records).

## Contents

- `Main_Project.py`: Data cleaning, feature engineering (`PAY_1`–`PAY_6`, bill/payment ratios), SMOTE class balancing, and baseline model comparison (Random Forest, Logistic Regression, KNN).
- `Data_Cleaning.py`: Standalone initial cleaning and exploratory validation script.
- `Visualizations/`: Modular EDA scripts covering default rates by age, credit limit, education, gender, marital status, past payment status, payment amounts, and feature correlations.

## Usage

The raw UCI Excel file (`default of credit card clients.xls`, ~5.5 MB) is excluded from Git. Download it from the [UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/350/default+of+credit+card+clients) and point `CREDIT_DEFAULT_DATA` to it (defaults to `data/default_of_credit_card_clients.xls`):

```bash
export CREDIT_DEFAULT_DATA=data/default_of_credit_card_clients.xls
python Main_Project.py
```
