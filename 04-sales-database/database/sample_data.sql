-- Fictional data for classroom practice.

INSERT INTO customer (name, email, city) VALUES
    ('Asha Sample', 'asha@example.com', 'Chennai'),
    ('Ravi Demo', 'ravi@example.com', 'Bengaluru'),
    ('Meera Test', 'meera@example.com', 'Hyderabad')
ON CONFLICT DO NOTHING;

INSERT INTO product (name, price) VALUES
    ('Notebook', 60.00),
    ('Pen', 15.00),
    ('Backpack', 1200.00),
    ('Water Bottle', 350.00)
ON CONFLICT DO NOTHING;

INSERT INTO sales (customer_id, product_id, quantity, unit_price)
SELECT c.customer_id, p.product_id, s.quantity, p.price
FROM (VALUES
    (1, 'asha@example.com', 'Notebook', 5),
    (2, 'ravi@example.com', 'Backpack', 1),
    (3, 'meera@example.com', 'Pen', 10)
) AS s (row_number, email, product, quantity)
JOIN customer c ON c.email = s.email
JOIN product p ON p.name = s.product
WHERE NOT EXISTS (SELECT 1 FROM sales)
ORDER BY s.row_number;
