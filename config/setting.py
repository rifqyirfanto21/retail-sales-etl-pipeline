#Input File Path

PRODUCTS_PATH = "data/products.csv"
STORES_PATH = "data/stores.csv"
TRANSACTIONS_PATH = "data/transactions.csv"
USERS_PATH = "data/users.json"

#Output File Path

OUTPUT_PATH = "warehouse/fact_sales.csv"

#DB Connection Settings
DB_CONFIG = {
    "host": "localhost",
    "port": "5432",
    "database": "retail-sales-etl-pipeline",
    "user": "test-purwa",
    "password": "purwade123"
}