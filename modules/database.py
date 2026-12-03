
import sqlite3
import pandas as pd


def create_database(df, db_name="datamind.db"):
    """
    Store a Pandas DataFrame in an SQLite database.
    """

    connection = sqlite3.connect(db_name)

    df.to_sql(
        "uploaded_data",
        connection,
        if_exists="replace",
        index=False
    )

    return connection


def run_query(connection, query):
    """
    Execute a SQL query and return the results.
    """

    result = pd.read_sql_query(query, connection)

    return result
