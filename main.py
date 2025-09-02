from config.setting import PRODUCTS_PATH, STORES_PATH, TRANSACTIONS_PATH, USERS_PATH, OUTPUT_PATH
from scripts.extract import extract_csv, extract_json
from scripts.transform import transform_data_products, transform_data_stores, transform_data_transactions, transform_data_users, merge_data
from scripts.load import save_to_csv, load_to_postgres

#Extract Files
products_df = extract_csv(PRODUCTS_PATH)
stores_df = extract_csv(STORES_PATH)
transactions_df = extract_csv(TRANSACTIONS_PATH)
users_df = extract_json(USERS_PATH)

#Transform Data
transformed_products = transform_data_products(products_df)
transformed_stores = transform_data_stores(stores_df)
transformed_transactions = transform_data_transactions(transactions_df)
transformed_users = transform_data_users(users_df)

merged_data = merge_data(transformed_products, transformed_stores, transformed_transactions, transformed_users)

# #Load Data to CSV
# save_to_csv(merged_data, OUTPUT_PATH)
# print(f"ETL successful, data saved to {OUTPUT_PATH}")

#Prepare Sale Fact Table
fact_sales = merged_data[["transaction_id", "user_id", "product_id", "store_id", "quantity", "transaction_date", "amount"]]

#Load Data to PostgreSQL
load_to_postgres(transformed_products, "dim_products")
load_to_postgres(transformed_stores, "dim_stores")
load_to_postgres(transformed_users, "dim_users")
load_to_postgres(fact_sales, "fact_sales")