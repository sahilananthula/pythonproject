from src.data_loader import DataLoader
from src.sales_analysis.total_sales import TotalSales
from src.sales_analysis.sales_by_region import SalesByRegion
from src.sales_analysis.top_products import TopProducts
from src.total_profit.total_profit import TotalProfit

# Load data once
loader = DataLoader("data/sales.csv")
data = loader.load_data()

if data is not None:
    data = loader.clean_data()
else:
    print("Error loading data")
    exit()

# Create objects
total_sales_obj = TotalSales(data)
sales_region_obj = SalesByRegion(data)
top_products_obj = TopProducts(data)
total_profit_obj = TotalProfit(data)

# MENU UI
while True:
    print("\n----- SALES ANALYSIS MENU -----")
    print("1. Total Sales")
    print("2. Total Profit")
    print("3. Sales by Region")
    print("4. Top 5 Products")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        result = total_sales_obj.calculate_total_sales()
        print("Total Sales:", round(result, 2))

    elif choice == "2":
        result = total_profit_obj.calculate_total_profit()
        print("Total Profit:", round(result, 2))

    elif choice == "3":
        result = sales_region_obj.calculate_sales_by_region()
        print("\nSales by Region:")
        print(result)

    elif choice == "4":
        result = top_products_obj.get_top_products()
        print("\nTop 5 Products by Sales:")
        print(result)

    elif choice == "5":
        print("Exiting...")
        break

    else:
        print("Invalid choice! Please try again.")