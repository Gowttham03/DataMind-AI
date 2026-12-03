
import pandas as pd


def load_csv(file):
    """
    Load a CSV file into a Pandas DataFrame.
    """

    try:
        df = pd.read_csv(file)

        return df

    except Exception as e:
        raise ValueError(f"Error loading CSV file: {e}")


def get_dataset_info(df):
    """
    Get basic information about the dataset.
    """

    info = {
        "rows": df.shape[0],
        "columns": df.shape[1],
        "column_names": list(df.columns),
        "missing_values": int(df.isnull().sum().sum())
    }

    return info
