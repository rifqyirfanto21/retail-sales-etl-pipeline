import pandas as pd
from datetime import datetime

def transform_data_products(products_df):
    products_df = products_df.drop_duplicates(subset=['product_id'])
    products_df['category'] = products_df['category'].str.strip().str.title()
    products_df['price'] = products_df['price'].str.replace('Rp.', '').str.replace('Rp', '').str.replace('.', '').str.strip()
    products_df['currency'] = 'IDR'
    products_df['price'] = pd.to_numeric(products_df['price'], errors='coerce')
    products_df['is_negative_price'] = products_df['price'] < 0 #refering to the original state before replacing the value
    products_df['price'] = products_df['price'].abs()
    products_df['is_NaN'] = products_df['price'].isna() #refering to the original state before replacing the value
    #after discussing with product owner, we agreed to fill NaN values with the mean
    products_df['price'] = products_df['price'].fillna(products_df['price'].mean())
    return products_df

def transform_data_stores(stores_df):
    stores_df = stores_df.drop_duplicates(subset=['store_id'])
    #after discussing with product owner, we agreed to change all 'Invalid City' or NaN to 'Jakarta' branch
    stores_df['location'] = stores_df['location'].str.replace('Invalid City', 'Jakarta')
    stores_df['location'] = stores_df['location'].fillna('Jakarta')
    stores_df['location'] = stores_df['location'].str.replace(r',.*$', '', regex=True) #removing the following details of a city
    return stores_df

def transform_data_transactions(transactions_df):
    transactions_df = transactions_df.drop_duplicates(subset=['transaction_id'])
    #after discussing with product owner, we agreed to remove the row containing transactions that have 0 quantity
    transactions_df = transactions_df[transactions_df['quantity'] != 0]
    transactions_df['quantity'] = transactions_df['quantity'].abs()
    #after further analysis, turns out there is a future date on the transaction_date, we agreed to flag the date
    transactions_df['transaction_date'] = transactions_df['transaction_date'].str.replace('future-', '')
    transactions_df['is_future_date'] = pd.to_datetime(transactions_df['transaction_date'], format='%d/%m/%Y') > pd.to_datetime(datetime.now().date())
    transactions_df['transaction_date'] = pd.to_datetime(transactions_df['transaction_date'], format='%d/%m/%Y').dt.strftime('%Y-%m-%d')

    return transactions_df

def transform_data_users(users_df):
    users_df = users_df.drop_duplicates(subset=['user_id'])
    #after further analysis, turns out there is a future date on the join_date, we agreed to flag the date
    users_df['join_date'] = users_df['join_date'].str.replace('future-', '')
    users_df['join_date'][11] = '2024-03-15' #manually fixing the format so it can match the other dates
    users_df['is_future_date'] = pd.to_datetime(users_df['join_date'], format='%Y-%m-%d') > pd.to_datetime(datetime.now().date())
    users_df['email'] = users_df['email'].replace('', None).str.lower().str.strip()
    #after discussing with product owner, we agreed to flag invalid emails and leave it as it is
    users_df['is_valid_email'] = users_df['email'].str.match(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$', na=False)

    return users_df

def merge_data(transformed_products, transformed_stores, transformed_transactions, transformed_users):
    merged_data = transformed_transactions.merge(transformed_products, on='product_id', how='left') \
                                            .merge(transformed_stores, on='store_id', how='left') \
                                            .merge(transformed_users, on='user_id', how='left')
    merged_data['amount'] = merged_data['quantity'] * merged_data['price']
    return merged_data.info()