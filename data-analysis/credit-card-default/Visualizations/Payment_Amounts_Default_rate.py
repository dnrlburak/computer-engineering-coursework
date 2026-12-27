import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats  # For statistical tests

file_path = os.environ.get("CREDIT_DEFAULT_DATA", "data/default_of_credit_card_clients.xls")  # Update with your file 
df = pd.read_excel(file_path, header = [0, 1])
df.columns = [f"{col[0]}_{col[1]}" if not pd.isna(col[0]) else col[1] for col in df.columns]
column_mapping = {
        'Unnamed: 0_ID': 'ID',
        'X1_LIMIT_BAL': 'LIMIT_BAL',
        'X2_SEX': 'SEX',
        'X3_EDUCATION': 'EDUCATION',
        'X4_MARRIAGE': 'MARRIAGE',
        'X5_AGE': 'AGE',
        'X6_PAY_0': 'PAY_0',
        'X7_PAY_2': 'PAY_2',
        'X8_PAY_3': 'PAY_3',
        'X9_PAY_4': 'PAY_4',
        'X10_PAY_5': 'PAY_5',
        'X11_PAY_6': 'PAY_6',
        'X12_BILL_AMT1': 'BILL_AMT1',
        'X13_BILL_AMT2': 'BILL_AMT2',
        'X14_BILL_AMT3': 'BILL_AMT3',
        'X15_BILL_AMT4': 'BILL_AMT4',
        'X16_BILL_AMT5': 'BILL_AMT5',
        'X17_BILL_AMT6': 'BILL_AMT6',
        'X18_PAY_AMT1': 'PAY_AMT1',
        'X19_PAY_AMT2': 'PAY_AMT2',
        'X20_PAY_AMT3': 'PAY_AMT3',
        'X21_PAY_AMT4': 'PAY_AMT4',
        'X22_PAY_AMT5': 'PAY_AMT5',
        'X23_PAY_AMT6': 'PAY_AMT6',
        'Y_default payment next month': 'DEFAULT'
    }

df = df.rename(columns=column_mapping)

# Create average payment amount feature
pay_amt_cols = ['PAY_AMT1', 'PAY_AMT2', 'PAY_AMT3', 'PAY_AMT4', 'PAY_AMT5', 'PAY_AMT6']
df['AVG_PAYMENT'] = df[pay_amt_cols].mean(axis=1)

# Visualization
plt.figure(figsize=(10,6))
sns.boxplot(x='DEFAULT', y='AVG_PAYMENT', data=df[df['AVG_PAYMENT'] < 50000])  # Filter outliers
plt.title('Payment Amounts by Default Status')
plt.ylabel('Average Payment Amount')
plt.xlabel('Default Status')
plt.show()

# Statistical test (Mann-Whitney U test - nonparametric)
group0 = df[df['DEFAULT'] == 0]['AVG_PAYMENT']
group1 = df[df['DEFAULT'] == 1]['AVG_PAYMENT']
u_stat, p_value = stats.mannwhitneyu(group0, group1)
print(f"Mann-Whitney U test p-value: {p_value:.205f}")
