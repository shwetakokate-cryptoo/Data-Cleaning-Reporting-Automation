import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


def generate_visualizations(file_path, output_folder="images"):
    """Generate and save automated visual summaries."""

    os.makedirs(output_folder, exist_ok=True)

    df = pd.read_csv(file_path)
    df["Order_Date"] = pd.to_datetime(df["Order_Date"])

    sns.set_theme(style="whitegrid")

    # 1. Sales by Category
    category_sales = (
        df.groupby("Category")["Sales"]
        .sum()
        .sort_values(ascending=False)
    )

    plt.figure(figsize=(8, 5))
    category_sales.plot(kind="bar")
    plt.title("Total Sales by Category")
    plt.xlabel("Category")
    plt.ylabel("Sales")
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.savefig(f"{output_folder}/sales_by_category.png")
    plt.close()

    # 2. Sales by Region
    region_sales = (
        df.groupby("Region")["Sales"]
        .sum()
        .sort_values(ascending=False)
    )

    plt.figure(figsize=(8, 5))
    region_sales.plot(kind="bar")
    plt.title("Total Sales by Region")
    plt.xlabel("Region")
    plt.ylabel("Sales")
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.savefig(f"{output_folder}/sales_by_region.png")
    plt.close()

    # 3. Sales Trend Over Time
    sales_trend = (
        df.groupby("Order_Date")["Sales"]
        .sum()
        .sort_index()
    )

    plt.figure(figsize=(10, 5))
    sales_trend.plot(marker="o")
    plt.title("Sales Trend Over Time")
    plt.xlabel("Order Date")
    plt.ylabel("Sales")
    plt.tight_layout()
    plt.savefig(f"{output_folder}/sales_trend.png")
    plt.close()

    print("\nVisualizations generated successfully.")
    print(f"Charts saved in the '{output_folder}' folder.")


if __name__ == "__main__":
    generate_visualizations("data/cleaned_data.csv")