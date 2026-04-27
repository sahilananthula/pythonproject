from src.data_loader import DataLoader
from src.sales_analysis.sales_by_region import SalesByRegion

loader = DataLoader("data/sales.csv")

data = loader.load_data()

if data is not None:
    data = loader.clean_data()

    sales_region = SalesByRegion(data)
    result = sales_region.calculate_sales_by_region()

    print("Sales by Region:")
    print(result)
else:
    print("Data could not be loaded")