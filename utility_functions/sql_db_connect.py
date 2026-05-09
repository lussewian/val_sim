from sqlalchemy import create_engine
from urllib.parse import quote_plus

def sql_create_engine(database):
    server = "localhost"

    connection_string = (
        "DRIVER={ODBC Driver 17 for SQL Server};"
        f"SERVER={server};"
        f"DATABASE={database};"
        "Trusted_Connection=yes;"
    )

    connection_url = f"mssql+pyodbc:///?odbc_connect={quote_plus(connection_string)}"

    engine = create_engine(connection_url)
    return engine