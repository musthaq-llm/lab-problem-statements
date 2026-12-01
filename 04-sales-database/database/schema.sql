-- Task 4.1: Create three tables: customer, product and sales.

CREATE TABLE IF NOT EXISTS customer (
    customer_id integer GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name        text NOT NULL CHECK (btrim(name) <> ''),
    email       text NOT NULL UNIQUE CHECK (email LIKE '%_@_%'),
    city        text NOT NULL CHECK (btrim(city) <> '')
);

CREATE TABLE IF NOT EXISTS product (
    product_id integer GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name       text NOT NULL UNIQUE CHECK (btrim(name) <> ''),
    price      numeric(12, 2) NOT NULL CHECK (price BETWEEN 0.01 AND 1000000000)
);

CREATE TABLE IF NOT EXISTS sales (
    sale_id     integer GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    customer_id integer NOT NULL REFERENCES customer,
    product_id  integer NOT NULL REFERENCES product,
    quantity    integer NOT NULL CHECK (quantity BETWEEN 1 AND 100000),
    unit_price  numeric(12, 2) NOT NULL CHECK (unit_price BETWEEN 0.01 AND 1000000000),
    total       numeric(18, 2) GENERATED ALWAYS AS (quantity * unit_price) STORED,
    sale_date   timestamptz NOT NULL DEFAULT now()
);
