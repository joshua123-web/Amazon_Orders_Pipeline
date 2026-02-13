import pandas as pd
from sqlalchemy import create_engine, text
import os
from dotenv import load_dotenv


# import in my environment variables

load_dotenv()

# postgres credentials
USERNAME = os.getenv("DB_USER")
PORT = os.getenv("PORT")
DB_NAME = os.getenv("DB_NAME")
PASSWORD = os.getenv("PASSWORD")
HOSTNAME = os.getenv("HOSTNAME")            

# mysql credentials
MYSQL_HOSTNAME = os.getenv("MYSQL_HOSTNAME")
MYSQL_PORT = os.getenv("MYSQL_PORT")
MYSQL_USER = os.getenv("MYSQL_USER")
MYSQL_PASSWORD = os.getenv("MYSQL_PASSWORD")
MYSQL_DBNAME = os.getenv("MYSQL_DBNAME")

# postgres connection

postgres_engine = create_engine(f'postgresql://{USERNAME}:{PASSWORD}@{HOSTNAME}:{PORT}/{DB_NAME}')


query = text("""SELECT product, order_date, quantity, unit_price, discount, tax, shipping_cost, total_amount, order_status, payment_method, customer, country, city, category, brand
            FROM orders
             INNER JOIN product USING (product_id)
             INNER JOIN payment_method USING (payment_id)
             INNER JOIN customer USING (customer_id)
             INNER JOIN country USING (country_id)
             INNER JOIN city USING (city_id)
             INNER JOIN category USING (category_id)
             INNER JOIN brand USING (brand_id)""")

try:
    p_df = pd.read_sql(query, postgres_engine)
except Exception as e:
    print('error retrieving data from postgress:', e)


# converting data types
p_df = p_df.astype({
    'product': 'string',
    'order_status': 'string',
    'payment_method': 'string',
    'customer': 'string',
    'country': 'string',
    'city': 'string',
    'category': 'string',
    'brand': 'string'
})

p_df['order_date'] = pd.to_datetime(p_df['order_date'])

# mysql connection

mysql_engine = create_engine(f"mysql+pymysql://{MYSQL_USER}:{MYSQL_PASSWORD}@{MYSQL_HOSTNAME}:{MYSQL_PORT}/{MYSQL_DBNAME}")

# create table within MySQL

table_create = text("""CREATE TABLE IF NOT EXISTS sales_data (
                    order_id INT PRIMARY KEY AUTO_INCREMENT,
                    product VARCHAR(200),
                    order_date DATE,
                    quantity INT,
                    unit_price FLOAT,
                    discount FLOAT,
                    tax FLOAT,
                    shipping_cost FLOAT,
                    total_amount FLOAT,
                    order_status VARCHAR(150),
                    payment_method VARCHAR(150),
                    customer VARCHAR(150),
                    country VARCHAR(150),
                    city VARCHAR(150),
                    category VARCHAR(150),
                    brand VARCHAR(150));""")

# create upsert

upsert_query = text("""
    INSERT INTO sales_data (
        product, order_date, quantity, unit_price, discount, tax,
        shipping_cost, total_amount, order_status, payment_method, customer,
        country, city, category, brand
    )
    VALUES (
        :product, :order_date, :quantity, :unit_price, :discount, :tax,
        :shipping_cost, :total_amount, :order_status, :payment_method, :customer,
        :country, :city, :category, :brand
    )
    ON DUPLICATE KEY UPDATE
        product = VALUES(product),
        order_date = VALUES(order_date),
        quantity = VALUES(quantity),
        unit_price = VALUES(unit_price),
        discount = VALUES(discount),
        tax = VALUES(tax),
        shipping_cost = VALUES(shipping_cost),
        total_amount = VALUES(total_amount),
        order_status = VALUES(order_status),
        payment_method = VALUES(payment_method),
        customer = VALUES(customer),
        country = VALUES(country),
        city = VALUES(city),
        category = VALUES(category),
        brand = VALUES(brand);
""")


# adding a unique constraint for upserts

unique = text("""ALTER TABLE sales_data
              ADD CONSTRAINT unique_sale UNIQUE(product, order_date, customer);""")

# migrate data into mysql
try:
    with mysql_engine.begin() as conn:
        conn.execute(table_create)
        try:
            conn.execute(unique)
        except Exception as e:
            print("Constraint already exists:", e)   
        for row in p_df.itertuples():
            conn.execute(upsert_query, {
            "product": row.product,
            "order_date": row.order_date,
            "quantity": row.quantity,
            "unit_price": row.unit_price,
            "discount": row.discount,
            "tax": row.tax,
            "shipping_cost": row.shipping_cost,
            "total_amount": row.total_amount,
            "order_status": row.order_status,
            "payment_method": row.payment_method,
            "customer": row.customer,
            "country": row.country,
            "city": row.city,
            "category": row.category,
            "brand": row.brand
    } )
except Exception as e:
    print("error loading data into MySQL:", e)


p_df.to_csv("amazon_sales.csv", index=False)