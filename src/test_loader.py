from data_loader import DataLoader
from total_sales import TotalSales
from total_profit import TotalProfit
from sales_by_region import SalesByRegion
from top_products import TopProducts

# Load data
loader = DataLoader("data/sales.csv")

data = loader.load_data()

if data is not None:
    data = loader.clean_data()

    # Module 1: Total Sales
    total_sales = TotalSales(data)
    sales_result = total_sales.calculate_total_sales()
    print("Total Sales:", round(sales_result, 2))

    # Module 2: Total Profit
    total_profit = TotalProfit(data)
    profit_result = total_profit.calculate_total_profit()
    print("Total Profit:", round(profit_result, 2))

    # Module 3: Sales by Region
    sales_region = SalesByRegion(data)
    region_result = sales_region.calculate_sales_by_region()
    print("\nSales by Region:")
    print(region_result)

    # Module 4: Top 5 Products by Sales
    top_products = TopProducts(data)
    top_result = top_products.get_top_products()
    print("\nTop 5 Products by Sales:")
    print(top_result)

else:
    print("Data could not be loaded")