
import pandas as pd
from modules.data_loader import load_csv, get_dataset_info

# Create sample dataset
data = {
    "Product": ["Laptop", "Phone", "Tablet"],
    "Sales": [50000, 30000, 20000]
}

df = pd.DataFrame(data)

# Get dataset information
info = get_dataset_info(df)

print("Dataset Preview:")
print(df)

print("\nDataset Information:")
print(info)
