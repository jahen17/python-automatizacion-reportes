import csv
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_FILE = BASE_DIR / "data" / "sales_data.csv"
OUTPUT_FILE = BASE_DIR / "data" / "processed_sales_report.csv"


def read_sales_data(file_path):
    sales = []

    try:
        with open(file_path, mode="r", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            for row in reader:
                row["quantity"] = int(row["quantity"])
                row["unit_price"] = float(row["unit_price"])
                row["total_sale"] = row["quantity"] * row["unit_price"]
                sales.append(row)

    except FileNotFoundError:
        print(f"Error: file not found: {file_path}")

    return sales


def filter_completed_sales(sales):
    return [
        sale for sale in sales
        if sale["order_status"].lower() == "completed"
    ]


def calculate_total_revenue(sales):
    return sum(sale["total_sale"] for sale in sales)


def calculate_revenue_by_category(sales):
    revenue_by_category = {}

    for sale in sales:
        category = sale["category"]
        revenue_by_category[category] = revenue_by_category.get(category, 0) + sale["total_sale"]

    return revenue_by_category


def calculate_revenue_by_city(sales):
    revenue_by_city = {}

    for sale in sales:
        city = sale["city"]
        revenue_by_city[city] = revenue_by_city.get(city, 0) + sale["total_sale"]

    return revenue_by_city


def get_best_selling_products(sales):
    products = {}

    for sale in sales:
        product = sale["product"]
        products[product] = products.get(product, 0) + sale["quantity"]

    return products


def export_processed_report(sales, output_file):
    fieldnames = [
        "order_id",
        "customer_name",
        "city",
        "product",
        "category",
        "quantity",
        "unit_price",
        "total_sale",
        "order_status"
    ]

    with open(output_file, mode="w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(sales)


def print_dictionary_report(title, data):
    print(f"\n{title}")
    print("-" * len(title))

    for key, value in sorted(data.items(), key=lambda item: item[1], reverse=True):
        if isinstance(value, float):
            print(f"{key}: S/ {value:.2f}")
        else:
            print(f"{key}: {value}")


def main():
    sales = read_sales_data(INPUT_FILE)

    if not sales:
        print("No sales data available.")
        return

    completed_sales = filter_completed_sales(sales)

    total_orders = len(sales)
    completed_orders = len(completed_sales)
    total_revenue = calculate_total_revenue(completed_sales)

    revenue_by_category = calculate_revenue_by_category(completed_sales)
    revenue_by_city = calculate_revenue_by_city(completed_sales)
    best_selling_products = get_best_selling_products(completed_sales)

    print("\nTECHSTORE SALES REPORT")
    print("======================")
    print(f"Total orders: {total_orders}")
    print(f"Completed orders: {completed_orders}")
    print(f"Total revenue: S/ {total_revenue:.2f}")

    print_dictionary_report("Revenue by Category", revenue_by_category)
    print_dictionary_report("Revenue by City", revenue_by_city)
    print_dictionary_report("Best-Selling Products by Quantity", best_selling_products)

    export_processed_report(completed_sales, OUTPUT_FILE)

    print(f"\nProcessed report generated successfully:")
    print(OUTPUT_FILE)


if __name__ == "__main__":
    main()