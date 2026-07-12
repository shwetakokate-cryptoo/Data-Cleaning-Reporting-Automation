import pandas as pd


def analyze_data(file_path):
    """Analyze cleaned sales data and generate key business metrics."""

    df = pd.read_csv(file_path)

    # Convert Order_Date back to datetime
    df["Order_Date"] = pd.to_datetime(df["Order_Date"])

    # Calculate KPIs
    total_sales = df["Sales"].sum()
    total_orders = df["Order_ID"].nunique()
    total_quantity = df["Quantity"].sum()
    average_sales = df["Sales"].mean()

    print("\n===== KEY PERFORMANCE INDICATORS =====")
    print(f"Total Sales: ₹{total_sales:,.2f}")
    print(f"Total Orders: {total_orders}")
    print(f"Total Quantity Sold: {total_quantity}")
    print(f"Average Sales per Record: ₹{average_sales:,.2f}")

    # Category analysis
    category_sales = (
        df.groupby("Category")["Sales"]
        .sum()
        .sort_values(ascending=False)
    )

    # Region analysis
    region_sales = (
        df.groupby("Region")["Sales"]
        .sum()
        .sort_values(ascending=False)
    )

    print("\n===== SALES BY CATEGORY =====")
    print(category_sales)

    print("\n===== SALES BY REGION =====")
    print(region_sales)

    return {
        "total_sales": total_sales,
        "total_orders": total_orders,
        "total_quantity": total_quantity,
        "average_sales": average_sales,
        "category_sales": category_sales,
        "region_sales": region_sales
    }


if __name__ == "__main__":
    analyze_data("data/cleaned_data.csv")