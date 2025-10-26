from prefect import flow, task
import pandas as pd
import requests
import sqlite3
from io import StringIO
import time

@task(retries=2, retry_delay_seconds=10, timeout_seconds=40) #ajouter un timeout pour éviter les blocages 2 retries de 10 sec signifie que si la tâche ne se termine pas dans 40 sec, il faudra réessayer 2 fois
def extract_data(url: str) -> pd.DataFrame:
    print("Extracting data from:", url)
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    df = pd.read_csv(StringIO(response.text), sep=';')
    print(f"Extracted {len(df)} rows")
    return df

@task
def transform_data(df: pd.DataFrame) -> pd.DataFrame:
    print("______________Transforming data______________")
    df = df[["stationcode","name","capacity","numdocksavailable","numbikesavailable",
             "is_renting","is_returning","nom_arrondissement_communes"]].dropna()
    df["capacity"] = df["capacity"].replace(0, pd.NA) #genre pour eviter la dicision par 0
    df["bike_availability"] = (df["numbikesavailable"] / df["capacity"]) * 100
    df = df.dropna(subset=["bike_availability"])
    print(f"Transformation complete: {len(df)} rows ready.")
    return df

@task
def load_data(df: pd.DataFrame, db_name: str = "velib_data.db"):
    print(f"Loading data into database: {db_name}")
    try:
        conn = sqlite3.connect(db_name, timeout=5)
        df.to_sql("velib_status", conn, if_exists="replace", index=False)
        print("Data loaded successfully.")
    except Exception as e:
        print(f" Error during load: {e}")
    finally:
        time.sleep(1)   # éviter “database locked”
        conn.close()

@flow(name="Velib_ETL_Prefect")
def etl_flow():
    url = "https://opendata.paris.fr/api/explore/v2.1/catalog/datasets/velib-disponibilite-en-temps-reel/exports/csv?lang=fr"
    df_raw = extract_data(url)
    df_clean = transform_data(df_raw)
    load_data(df_clean)

if __name__ == "__main__":
    etl_flow()
