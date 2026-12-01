-- Task 4.4: Allow only adding and reading records.
-- Needs a psql variable named app_password.

-- 1. The app signs in as sales_app, which can only add and read.
SELECT 'CREATE ROLE sales_app LOGIN'
WHERE NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = 'sales_app') \gexec
ALTER ROLE sales_app NOSUPERUSER NOCREATEDB NOCREATEROLE PASSWORD :'app_password';

REVOKE ALL ON SCHEMA public FROM PUBLIC;
REVOKE ALL ON customer, product, sales FROM PUBLIC, sales_app;
GRANT USAGE ON SCHEMA public TO sales_app;
GRANT SELECT ON customer, product, sales TO sales_app;
GRANT INSERT (name, email, city) ON customer TO sales_app;
GRANT INSERT (name, price) ON product TO sales_app;
GRANT INSERT (customer_id, product_id, quantity, unit_price) ON sales TO sales_app;

-- 2. Triggers also stop changes made by other database users.
CREATE OR REPLACE FUNCTION block_changes() RETURNS trigger
LANGUAGE plpgsql AS $$
BEGIN
    RAISE EXCEPTION '% is not allowed. Records can only be added and read.', TG_OP;
END;
$$;

CREATE OR REPLACE TRIGGER no_changes BEFORE UPDATE OR DELETE OR TRUNCATE ON customer
    FOR EACH STATEMENT EXECUTE FUNCTION block_changes();
CREATE OR REPLACE TRIGGER no_changes BEFORE UPDATE OR DELETE OR TRUNCATE ON product
    FOR EACH STATEMENT EXECUTE FUNCTION block_changes();
CREATE OR REPLACE TRIGGER no_changes BEFORE UPDATE OR DELETE OR TRUNCATE ON sales
    FOR EACH STATEMENT EXECUTE FUNCTION block_changes();
