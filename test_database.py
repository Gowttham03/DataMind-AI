
import pandas as pd

from modules.database import create_database, run_query

# Sample dataset
data = {
    "Product": ["Laptop", "Phone", "Tablet"],
    "Sales": [50000, 30000, 20000]
}

df = pd.DataFrame(data)

# Create SQLite database
connection = create_database(df)

# Execute SQL query
query = """
SELECT Product, Sales
FROM uploaded_data
WHERE Sales > 25000
"""

result = run_query(connection, query)

print("SQL Query Results:")
print(result)

connection.close()
