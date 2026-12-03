
import pandas as pd

from modules.ai_insights import generate_insights

result = pd.DataFrame({
    "Product": ["Laptop", "Phone"],
    "Sales": [50000, 30000]
})

question = "Which product has the highest sales?"

insights = generate_insights(question, result)

print("AI Business Insights:")
print(insights)
