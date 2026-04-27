from src.data_loader import DataLoader
from src.total_profit.total_profit import TotalProfit

loader = DataLoader("data/sales.csv")

data = loader.load_data()

if data is not None:
    data = loader.clean_data()

    total_profit = TotalProfit(data)
    result = total_profit.calculate_total_profit()

    print("Total Profit:", round(result, 2))
else:
    print("Data could not be loaded")