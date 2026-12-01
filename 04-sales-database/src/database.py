"""Add and read records in PostgreSQL. There is no code to change or delete records."""
import os
from decimal import Decimal, InvalidOperation

import psycopg
from psycopg import errors
from psycopg.rows import dict_row


def run(sql, values=()):
    """Run one SQL statement and return the rows."""
    url = os.getenv("DATABASE_URL")
    if not url:
        raise RuntimeError("DATABASE_URL is not set.")
    try:
        with psycopg.connect(url, row_factory=dict_row, connect_timeout=10) as connection:
            return connection.execute(sql, values).fetchall()
    except errors.UniqueViolation:
        raise ValueError("This record already exists.") from None
    except (errors.CheckViolation, psycopg.DataError):
        raise ValueError("One of the values is not allowed.") from None
    except psycopg.OperationalError:
        raise RuntimeError("Could not connect to the database.") from None
    except psycopg.Error as error:
        raise RuntimeError(error.diag.message_primary or "Database error.") from None


def clean(value, name):
    value = str(value).strip()
    if not value:
        raise ValueError(f"Enter the {name}.")
    return value


# Add records

def add_customer(name, email, city):
    values = (clean(name, "name"), clean(email, "email").lower(), clean(city, "city"))
    return run("INSERT INTO customer (name, email, city) VALUES (%s, %s, %s) RETURNING *", values)[0]


def add_product(name, price):
    try:
        price = Decimal(str(price))
    except InvalidOperation:
        raise ValueError("Enter the price as a number.") from None
    values = (clean(name, "name"), price)
    return run("INSERT INTO product (name, price) VALUES (%s, %s) RETURNING *", values)[0]


def add_sale(customer_id, product_id, quantity):
    """The price comes from the product table."""
    rows = run(
        """INSERT INTO sales (customer_id, product_id, quantity, unit_price)
           SELECT c.customer_id, p.product_id, %s::integer, p.price
           FROM customer c, product p
           WHERE c.customer_id = %s AND p.product_id = %s
           RETURNING *""",
        (quantity, customer_id, product_id),
    )
    if not rows:
        raise ValueError("The customer or product was not found.")
    return rows[0]


# Read records

def list_customers(search=""):
    return run(
        """SELECT * FROM customer
           WHERE strpos(lower(name || ' ' || email || ' ' || city), lower(%s)) > 0
           ORDER BY customer_id""",
        (search.strip(),),
    )


def list_products(search=""):
    return run(
        """SELECT * FROM product
           WHERE strpos(lower(name), lower(%s)) > 0
           ORDER BY product_id""",
        (search.strip(),),
    )


def list_sales(search=""):
    return run(
        """SELECT s.sale_id, c.name AS customer, p.name AS product,
                  s.quantity, s.unit_price, s.total, s.sale_date
           FROM sales s
           JOIN customer c USING (customer_id)
           JOIN product p USING (product_id)
           WHERE strpos(lower(c.name || ' ' || p.name), lower(%s)) > 0
           ORDER BY s.sale_id""",
        (search.strip(),),
    )
