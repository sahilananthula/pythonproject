class TotalSales:
    def __init__(self, data):
        self.data = data

    def calculate_total_sales(self):
        total = self.data["Sales"].sum()
        return total