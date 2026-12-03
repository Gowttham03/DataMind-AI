
import plotly.express as px


def create_auto_chart(question, result):

    if result.empty or len(result.columns) < 2:
        return None, "No suitable data for visualization"

    question = question.lower()

    # Identify numeric and categorical columns
    numeric_columns = result.select_dtypes(
        include="number"
    ).columns.tolist()

    categorical_columns = result.select_dtypes(
        exclude="number"
    ).columns.tolist()

    if not numeric_columns or not categorical_columns:
        return None, "Suitable columns not found"

    x_column = categorical_columns[0]
    y_column = numeric_columns[0]

    # Automatically select chart type

    if any(word in question for word in [
        "trend", "over time", "monthly",
        "yearly", "growth", "timeline"
    ]):

        chart_type = "Line Chart"

        fig = px.line(
            result,
            x=x_column,
            y=y_column,
            markers=True,
            title=f"{y_column} Trend"
        )

    elif any(word in question for word in [
        "percentage", "proportion", "share",
        "distribution", "breakdown"
    ]) and len(result) <= 10:

        chart_type = "Pie Chart"

        fig = px.pie(
            result,
            names=x_column,
            values=y_column,
            title=f"{y_column} Distribution"
        )

    else:

        chart_type = "Bar Chart"

        fig = px.bar(
            result,
            x=x_column,
            y=y_column,
            title=f"{y_column} by {x_column}",
            text=y_column
        )

    fig.update_layout(
        template="plotly_white",
        xaxis_title=x_column,
        yaxis_title=y_column
    )

    return fig, chart_type
