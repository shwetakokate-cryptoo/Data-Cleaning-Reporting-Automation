import os
import pandas as pd


def generate_excel_report(
    input_file="data/cleaned_data.csv",
    output_file="reports/automated_report.xlsx"
):
    """Generate an automated Excel report from cleaned data."""

    os.makedirs("reports", exist_ok=True)

    df = pd.read_csv(input_file)

    # Calculate KPIs
    kpi_data = {
        "Metric": [
            "Total Sales",
            "Total Orders",
            "Total Quantity Sold",
            "Average Sales"
        ],
        "Value": [
            df["Sales"].sum(),
            df["Order_ID"].nunique(),
            df["Quantity"].sum(),
            df["Sales"].mean()
        ]
    }

    kpi_df = pd.DataFrame(kpi_data)

    # Sales by Category
    category_sales = (
        df.groupby("Category", as_index=False)["Sales"]
        .sum()
        .sort_values("Sales", ascending=False)
    )

    # Sales by Region
    region_sales = (
        df.groupby("Region", as_index=False)["Sales"]
        .sum()
        .sort_values("Sales", ascending=False)
    )

    # Write all reports to Excel
    with pd.ExcelWriter(output_file, engine="openpyxl") as writer:
        df.to_excel(
            writer,
            sheet_name="Cleaned Data",
            index=False
        )

        kpi_df.to_excel(
            writer,
            sheet_name="KPI Summary",
            index=False
        )

        category_sales.to_excel(
            writer,
            sheet_name="Category Analysis",
            index=False
        )

        region_sales.to_excel(
            writer,
            sheet_name="Region Analysis",
            index=False
        )

    print("\n===== REPORT GENERATION =====")
    print("Automated Excel report generated successfully.")
    print(f"Report saved to: {output_file}")


if __name__ == "__main__":
    generate_excel_report()