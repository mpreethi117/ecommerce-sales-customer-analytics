
import pandas as pd
from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from getpass import getpass

file_path = r"C:\Users\Preethi M\Music\DATA ANALYST PROJECTS\PROJECT 1 - ECOMMERCE ANALYTICS\SQL\Superstore_Cleaned.csv"

df = pd.read_csv(file_path)

df.columns = [
    "row_id", "order_id", "order_date", "ship_date",
    "ship_mode", "customer_id", "customer_name",
    "segment", "country", "city", "state", "postal_code",
    "region", "product_id", "category", "sub_category",
    "product_name", "sales", "quantity", "discount", "profit"
]

df["order_date"] = pd.to_datetime(df["order_date"], format="mixed", dayfirst=False)
df["ship_date"] = pd.to_datetime(df["ship_date"], format="mixed", dayfirst=False)

password = getpass("Enter MySQL root password: ")

connection_url = URL.create(
    "mysql+pymysql",
    username="root",
    password=password,
    host="localhost",
    database="ecommerce_analytics"
)

engine = create_engine(connection_url)

df.to_sql("superstore", con=engine, if_exists="append",
          index=False, chunksize=1000)

print("Data imported successfully!")
print("Total rows imported:", len(df))
