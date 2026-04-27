import pandas as pd

class DataLoader:
    def __init__(self, file_path):
        self.file_path = file_path
        self.data = None

    def load_data(self):
        try:
            self.data = pd.read_csv(self.file_path, encoding='latin1')
            print("Data loaded successfully")
            return self.data
        except:
            print("Error loading file")
            return None

    def clean_data(self):
        if self.data is not None:
            # remove missing values
            self.data = self.data.dropna()

            # fix date column
            if "Order Date" in self.data.columns:
                self.data["Order Date"] = pd.to_datetime(
                    self.data["Order Date"], errors='coerce'
                )

            print("Data cleaned successfully")
            return self.data
        else:
            print("No data available")
            return None