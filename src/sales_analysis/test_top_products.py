from src.data_loader import DataLoader
from src.sales_analysis.top_products import TopProducts

loader = DataLoader("data/sales.csv")

data = loader.load_data()

if data is not None:
    data = loader.clean_data()

    top_products = TopProducts(data)
    result = top_products.get_top_products()

    print("Top 5 Products by Sales:")
    print(result)
else:
    print("Data could not be loaded")