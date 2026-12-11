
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
    Execute read-only SQL queries on uploaded_data.
    """

    allowed_functions = {
        "abs", "avg", "count", "date", "datetime",
        "julianday", "max", "min", "round", "strftime",
        "sum", "time", "total", "trim", "upper",
        "lower", "length", "substr", "coalesce",
        "ifnull", "nullif", "replace", "instr",
        "group_concat", "typeof"
    }

    def authorizer(action, arg1, arg2, database, trigger):
        # Allow SELECT statements
        if action == sqlite3.SQLITE_SELECT:
            return sqlite3.SQLITE_OK

        # Allow recursive CTE queries
        if action == sqlite3.SQLITE_RECURSIVE:
            return sqlite3.SQLITE_OK

        # Allow reading only from uploaded_data
        if action == sqlite3.SQLITE_READ:
            if arg1 == "uploaded_data":
                return sqlite3.SQLITE_OK
            return sqlite3.SQLITE_DENY

        # Allow only approved SQL functions
        if action == sqlite3.SQLITE_FUNCTION:
            function_name = (arg2 or arg1 or "").lower()

            if function_name in allowed_functions:
                return sqlite3.SQLITE_OK

            return sqlite3.SQLITE_DENY

        # Deny every other database operation
        return sqlite3.SQLITE_DENY

    try:
        connection.set_authorizer(authorizer)

        result = pd.read_sql_query(query, connection)

        return result

    finally:
        # Remove the authorizer after query execution
        connection.set_authorizer(None)
