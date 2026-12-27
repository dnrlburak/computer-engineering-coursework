import os
import pandas as pd
import numpy as np

def load_and_clean_data(file_path):
    """
    Load the Excel file and perform initial cleaning steps.
    
    Args:
        file_path (str): Path to the Excel file
        
    Returns:
        pd.DataFrame: Cleaned DataFrame
    """
    # Load the data
    try:
        df = pd.read_excel(file_path, header = [0, 1])
        df.columns = [f"{col[0]}_{col[1]}" if not pd.isna(col[0]) else col[1] for col in df.columns]
    except Exception as e:
        print(f"Error loading file: {e}")
        return None
    
    # Basic data inspection
    print("=== Initial Data Overview ===")
    print(f"Shape: {df.shape}")
    print("\nFirst 5 rows:")
    print(df.head())
    print("\nData types:")
    print(df.dtypes)
    
    # Check for missing values
    print("\n=== Missing Values ===")
    missing_values = df.isnull().sum()
    print(missing_values[missing_values > 0])
    
    # Check for duplicates
    print("\n=== Duplicate Rows ===")
    duplicates = df.duplicated().sum()
    print(f"Number of duplicate rows: {duplicates}")
    
    # Data cleaning steps
    print("\n=== Cleaning Data ===")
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
    # 1. Handle missing values (if any)
    # For this dataset, we'll drop rows with critical missing values
    # But first check if there are any
    if df.isnull().sum().sum() > 0:
        df.dropna(subset=['default payment next month'], inplace=True)
        print(f"Dropped rows with missing target values")
    
    # 2. Check for invalid values in categorical columns
    # Gender (1 = male, 2 = female)
    invalid_gender = df[~df['SEX'].isin([1, 2])]
    if not invalid_gender.empty:
        print(f"Found {len(invalid_gender)} invalid gender entries - will remove")
        df = df[df['SEX'].isin([1, 2])]
    
    # Education (1-4)
    invalid_edu = df[~df['EDUCATION'].isin([1, 2, 3, 4])]
    if not invalid_edu.empty:
        print(f"Found {len(invalid_edu)} invalid education entries - will remove")
        df = df[df['EDUCATION'].isin([1, 2, 3, 4])]
    
    # Marriage (1-3)
    invalid_marriage = df[~df['MARRIAGE'].isin([1, 2, 3])]
    if not invalid_marriage.empty:
        print(f"Found {len(invalid_marriage)} invalid marriage entries - will remove")
        df = df[df['MARRIAGE'].isin([1, 2, 3])]
    
    # 3. Handle payment status outliers (should be between -2 and 9)
    pay_columns = ['PAY_0', 'PAY_2', 'PAY_3', 'PAY_4', 'PAY_5', 'PAY_6']
    for col in pay_columns:
        invalid_pay = df[~df[col].isin(range(-2, 10))]
        if not invalid_pay.empty:
            print(f"Found {len(invalid_pay)} invalid entries in {col} - will remove")
            df = df[df[col].isin(range(-2, 10))]
    
    # 4. Handle negative bill amounts (which don't make sense)
    bill_columns = ['BILL_AMT1', 'BILL_AMT2', 'BILL_AMT3', 'BILL_AMT4', 'BILL_AMT5', 'BILL_AMT6']
    for col in bill_columns:
        negative_bills = df[df[col] < 0]
        if not negative_bills.empty:
            print(f"Found {len(negative_bills)} negative values in {col} - will set to 0")
            df[col] = df[col].clip(lower=0)
    
    # 5. Handle payment amounts (should be positive)
    pay_amt_columns = ['PAY_AMT1', 'PAY_AMT2', 'PAY_AMT3', 'PAY_AMT4', 'PAY_AMT5', 'PAY_AMT6']
    for col in pay_amt_columns:
        negative_payments = df[df[col] < 0]
        if not negative_payments.empty:
            print(f"Found {len(negative_payments)} negative values in {col} - will set to 0")
            df[col] = df[col].clip(lower=0)
    
    # 6. Handle age outliers (assuming reasonable range is 18-100)
    invalid_age = df[(df['AGE'] < 18) | (df['AGE'] > 100)]
    if not invalid_age.empty:
        print(f"Found {len(invalid_age)} invalid age entries - will remove")
        df = df[(df['AGE'] >= 18) & (df['AGE'] <= 100)]
    
    # 7. Handle credit limit (should be positive)
    negative_limit = df[df['LIMIT_BAL'] <= 0]
    if not negative_limit.empty:
        print(f"Found {len(negative_limit)} invalid credit limits - will remove")
        df = df[df['LIMIT_BAL'] > 0]
    
    # Final check
    print("\n=== Cleaned Data Summary ===")
    print(f"Final shape: {df.shape}")
    print("\nMissing values after cleaning:")
    print(df.isnull().sum())
    
    return df

# Example usage
if __name__ == "__main__":
    file_path = os.environ.get("CREDIT_DEFAULT_DATA", "data/default_of_credit_card_clients.xls")  # Update with your file path
    cleaned_data = load_and_clean_data(file_path)
    
    # Save cleaned data
    output_path = os.environ.get("CREDIT_DEFAULT_CLEANED", "data/cleaned_credit_card_clients.csv")
    cleaned_data.to_csv(output_path, index=False)
    print(f"\nCleaned data saved to {output_path}")
    
