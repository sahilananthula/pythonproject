from src.data_loader import DataLoader
from src.sales_analysis.total_sales import TotalSales

loader = DataLoader("data/sales.csv")

data = loader.load_data()

if data is not None:
    data = loader.clean_data()

    total_sales = TotalSales(data)
    result = total_sales.calculate_total_sales()

    print("Total Sales:", round(result, 2))
else:
    print("Data could not be loaded")