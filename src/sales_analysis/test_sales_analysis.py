from src.data_loader import DataLoader
from src.sales_analysis.total_sales import TotalSales
from src.sales_analysis.sales_by_region import SalesByRegion
from src.sales_analysis.top_products import TopProducts

# Load data
loader = DataLoader("data/sales.csv")
data = loader.load_data()

if data is not None:
    data = loader.clean_data()

    # 1. Total Sales
    total_sales = TotalSales(data)
    sales_result = total_sales.calculate_total_sales()
    print("Total Sales:", round(sales_result, 2))
    print()

    # 2. Sales by Region
    sales_region = SalesByRegion(data)
    region_result = sales_region.calculate_sales_by_region()
    print("Sales by Region:")
    print(region_result)
    print()

    # 3. Top 5 Products
    top_products = TopProducts(data)
    product_result = top_products.get_top_products()
    print("Top 5 Products by Sales:")
    print(product_result)

else:
    print("Data could not be loaded")