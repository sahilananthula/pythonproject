class TotalProfit:
    def __init__(self, data):
        self.data = data

    def calculate_total_profit(self):
        total = self.data["Profit"].sum()
        return total