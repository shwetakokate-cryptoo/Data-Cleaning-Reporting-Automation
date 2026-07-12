import pandas as pd


def load_data(file_path):
    """Load the raw CSV dataset."""
    df = pd.read_csv(file_path)
    print("Raw data loaded successfully.")
    return df


def clean_data(df):
    """Clean missing values, duplicates, text, dates, and data types."""

    print("\n===== STARTING DATA CLEANING =====")

    # 1. Remove duplicate rows
    duplicates = df.duplicated().sum()
    df = df.drop_duplicates()
    print(f"Duplicate rows removed: {duplicates}")

    # 2. Handle missing customer names
    df["Customer_Name"] = df["Customer_Name"].fillna("Unknown")

    # 3. Handle missing Sales with median
    df["Sales"] = df["Sales"].fillna(df["Sales"].median())

    # 4. Handle missing Quantity with median
    df["Quantity"] = df["Quantity"].fillna(df["Quantity"].median())

    # 5. Standardize text formatting
    df["Customer_Name"] = df["Customer_Name"].str.strip().str.title()
    df["Category"] = df["Category"].str.strip().str.title()
    df["Region"] = df["Region"].str.strip().str.title()

    # 6. Convert mixed date formats
    df["Order_Date"] = pd.to_datetime(
        df["Order_Date"],
        format="mixed",
        dayfirst=True,
        errors="coerce"
    )

    # 7. Convert Quantity to integer
    df["Quantity"] = df["Quantity"].astype(int)

    print("Data cleaning completed successfully.")

    return df


def save_cleaned_data(df, output_path):
    """Save cleaned data to a CSV file."""
    df.to_csv(output_path, index=False)
    print(f"Cleaned data saved to: {output_path}")


if __name__ == "__main__":
    input_file = "data/raw_data.csv"
    output_file = "data/cleaned_data.csv"

    data = load_data(input_file)
    cleaned_data = clean_data(data)
    save_cleaned_data(cleaned_data, output_file)

    print("\n===== CLEANED DATA PREVIEW =====")
    print(cleaned_data.head())

    print("\n===== MISSING VALUES AFTER CLEANING =====")
    print(cleaned_data.isnull().sum())