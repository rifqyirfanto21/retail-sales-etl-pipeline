# Retail Sales ETL Pipeline

## Motivation / Problem Statement

This project was created as a personal training exercise to practice building an end-to-end ETL (Extract, Transform, Load) pipeline for retail sales data. The goal is to learn how to clean, transform, and integrate multiple data sources into a single, analysis-ready dataset.

## Project Overview

This ETL pipeline processes raw retail sales data from CSV and JSON files, cleans and transforms the data, and outputs a consolidated fact table for further analysis. The pipeline now supports importing cleaned data directly into a PostgreSQL database for advanced analytics and reporting.

### Features

- Extracts data from multiple sources (`products.csv`, `stores.csv`, `transactions.csv`, `users.json`)
- Cleans and standardizes product, store, transaction, and user data
- Handles missing values, duplicates, and inconsistent formats
- Flags future dates and invalid email addresses
- Merges all data into a single fact table (`fact_sales.csv`)
- **New:** Imports cleaned data into a PostgreSQL database using SQLAlchemy
- Includes a ready-to-use database schema (`warehouse/schema.sql`)

## Project Structure

```
.
├── config/
│   └── setting.py
├── data/
│   ├── products.csv
│   ├── stores.csv
│   ├── transactions.csv
│   └── users.json
├── scripts/
│   ├── extract.py
│   ├── load.py
│   ├── transform.py
│   └── db_connect.py
├── warehouse/
│   ├── fact_sales.csv
│   └── schema.sql
├── main.py
├── requirements.txt
└── README.md
```

## How to Run

1. **Install dependencies**  
   Run the following command to install required packages:
   ```sh
   pip install -r requirements.txt
   ```

2. **Run the ETL pipeline**  
   Execute the main script:
   ```sh
   python main.py
   ```

3. **Output**  
   - The cleaned and merged data will be saved to `warehouse/fact_sales.csv`.
   - The cleaned data will also be imported into the PostgreSQL database specified in `config/setting.py`.

## Database Integration

- The pipeline uses SQLAlchemy to connect and import data into PostgreSQL.
- Database connection settings are configured in `config/setting.py` (`DB_CONFIG`).
- The database schema is defined in `warehouse/schema.sql` and includes dimension tables (`DIM_PRODUCTS`, `DIM_STORES`, `DIM_USERS`) and a fact table (`FACT_SALES`).

## Data Sources

- `data/products.csv`: Product catalog
- `data/stores.csv`: Store information
- `data/transactions.csv`: Sales transactions
- `data/users.json`: User/customer data

## Scripts

- [`scripts/extract.py`](scripts/extract.py): Functions to extract CSV and JSON data
- [`scripts/transform.py`](scripts/transform.py): Data cleaning and transformation logic
- [`scripts/load.py`](scripts/load.py): Functions to save processed data to CSV and import to PostgreSQL
- [`scripts/db_connect.py`](scripts/db_connect.py): Database connection utility

## Configuration

- [`config/setting.py`](config/setting.py): File paths for input and output data, and database connection settings

## Output

- [`warehouse/fact_sales.csv`](warehouse/fact_sales.csv): Final fact table containing cleaned and merged sales data
- PostgreSQL database tables: See `warehouse/schema.sql` for structure

## License

This project is for personal training and educational purposes.
