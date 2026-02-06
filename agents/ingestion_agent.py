# ingestion_agent.py
import pandas as pd

class IngestionAgent:
    def __init__(self, filepath):
        self.filepath = filepath
        self.data = None

    def load_data(self):
        """Load CSV data"""
        try:
            self.data = pd.read_csv(self.filepath)
            print(f"Data loaded successfully. {len(self.data)} records found.")
        except Exception as e:
            print(f"Error loading data: {e}")

    def validate_data(self):
        """Simple data validation"""
        if self.data is None:
            print("No data to validate.")
            return
        missing = self.data.isnull().sum()
        print("Missing values per column:")
        print(missing)

    def get_data(self):
        """Return ready-to-use data"""
        if self.data is None:
            print("Data not loaded yet!")
            return None
        return self.data
