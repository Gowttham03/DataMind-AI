
import pandas as pd

from modules.visualizations import create_bar_chart

data = {
    "Product": ["Laptop", "Phone", "Tablet"],
    "Sales": [50000, 30000, 20000]
}

df = pd.DataFrame(data)

fig = create_bar_chart(
    df,
    "Product",
    "Sales"
)

fig.show()
