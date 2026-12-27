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



# Map education codes to meaningful labels
edu_mapping = {1: 'Graduate School', 2: 'University', 3: 'High School', 4: 'Others'}
df['EDUCATION_GROUP'] = df['EDUCATION'].map(edu_mapping)

# Calculate default rates
edu_default = df.groupby('EDUCATION_GROUP')['DEFAULT'].mean().reset_index()

# Visualization
plt.figure(figsize=(10,5))
sns.barplot(x='EDUCATION_GROUP', y='DEFAULT', data=edu_default, order=edu_mapping.values())
plt.title('Default Rate by Education Level')
plt.ylabel('Default Probability')
plt.xlabel('Education Level')
plt.xticks(rotation=45)
plt.show()

# Statistical test (ANOVA)
groups = [group['DEFAULT'].values for name, group in df.groupby('EDUCATION')]
f_stat, p_value = stats.f_oneway(*groups)
print(f"ANOVA p-value: {p_value:.40f}")
