import pandas as pd
import sqlite3
from datetime import datetime

def extract_data(file_path):
    """Extract: Read data from CSV file"""
    print(f"Extracting data from {file_path}...")
    
    # Read the CSV file
    df = pd.read_csv(file_path)
    
    print(f"Extracted {len(df)} records")
    return df

def transform_data(df):
    """Transform: Clean and enrich the data"""
    print("Transforming data...")
    
    # 1. Fix customer names (proper case)
    df['customer'] = df['customer'].str.title()
    
    # 2. Convert date to datetime
    df['date'] = pd.to_datetime(df['date'])
    
    # 3. Calculate total sale amount
    df['total_amount'] = df['quantity'] * df['price']
    
    # 4. Add day of week
    df['day_of_week'] = df['date'].dt.day_name()
    
    # 5. Add product category
    def categorize_product(product):
        if product in ['Laptop', 'Monitor']:
            return 'Computers'
        elif product in ['Mouse', 'Keyboard']:
            return 'Accessories'
        else:
            return 'Audio'
    
    df['category'] = df['product'].apply(categorize_product)
    
    # 6. Remove any rows with missing data
    df = df.dropna()
    
    print(f"Transformed data: {len(df)} records")
    return df

def load_data(df, db_name='sales.db'):
    """Load: Save data to SQLite database"""
    print(f"Loading data to {db_name}...")
    
    # Connect to SQLite database (creates file if doesn't exist)
    conn = sqlite3.connect(db_name)
    
    # Save dataframe to database
    df.to_sql('sales', conn, if_exists='replace', index=False)
    
    # Create a summary table
    summary = df.groupby('category').agg({
        'total_amount': ['sum', 'mean', 'count']
    }).round(2)
    
    summary.columns = ['total_sales', 'avg_sale', 'num_sales']
    summary.to_sql('sales_summary', conn, if_exists='replace')
    
    conn.close()
    print("Data loaded successfully!")

def run_etl():
    """Run the complete ETL pipeline"""
    print("Starting ETL Pipeline...")
    print("-" * 50)
    
    # Extract
    raw_data = extract_data('sales_data.csv')

    # Transform
    clean_data = transform_data(raw_data)
    
    # Load
    load_data(clean_data)
    
    print("-" * 50)
    print("ETL Pipeline completed!")


if __name__ == "__main__":
    run_etl()