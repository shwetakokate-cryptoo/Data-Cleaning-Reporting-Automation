from src.data_cleaning import load_data, clean_data, save_cleaned_data
from src.data_analysis import analyze_data
from src.visualization import generate_visualizations
from src.generate_report import generate_excel_report


def main():
    print("\n======================================")
    print(" DATA CLEANING & REPORTING AUTOMATION")
    print("======================================")

    raw_file = "data/raw_data.csv"
    cleaned_file = "data/cleaned_data.csv"

    # Step 1: Load raw data
    data = load_data(raw_file)

    # Step 2: Clean data
    cleaned_data = clean_data(data)

    # Step 3: Save cleaned data
    save_cleaned_data(cleaned_data, cleaned_file)

    # Step 4: Analyze data
    analyze_data(cleaned_file)

    # Step 5: Generate visualizations
    generate_visualizations(cleaned_file)

    # Step 6: Generate Excel report
    generate_excel_report(cleaned_file)

    print("\n======================================")
    print(" AUTOMATION COMPLETED SUCCESSFULLY!")
    print("======================================")
    print("Cleaned data: data/cleaned_data.csv")
    print("Charts: images/")
    print("Excel report: reports/automated_report.xlsx")


if __name__ == "__main__":
    main()