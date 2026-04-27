class TopProducts:
    def __init__(self, data):
        self.data = data

    def get_top_products(self):
        result = (
            self.data.groupby("Product Name")["Sales"]
            .sum()
            .sort_values(ascending=False)
            .head(5)
        )
        return result