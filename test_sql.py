
from modules.sql_generator import generate_sql

columns = ["Product", "Sales"]

question = "Show products with sales above 25000"

sql = generate_sql(question, columns)

print("Generated SQL:")
print(sql)
