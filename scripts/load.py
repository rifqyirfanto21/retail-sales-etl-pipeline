import pandas as pd
from scripts.db_connect import get_db_connection

#Save Dataframe to CSV
def save_to_csv(df: pd.DataFrame, path: str):
    df.to_csv(path, index=False)

#Save Dataframe to PostgreSQL DB
def load_to_postgres(df: pd.DataFrame, table_name: str, if_exists="append"):
    engine = get_db_connection()
    df.to_sql(table_name, engine, if_exists=if_exists, index=False)
    print(f"Data loaded to table {table_name} successfully.")