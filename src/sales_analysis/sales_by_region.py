class SalesByRegion:
    def __init__(self, data):
        self.data = data

    def calculate_sales_by_region(self):
        result = self.data.groupby("Region")["Sales"].sum()
        return result