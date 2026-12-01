"""Task 4.2: Add and browse records using forms."""
import streamlit as st

from src import database as db


def save(add, *values):
    """Add one record and show the result."""
    try:
        record = add(*values)
    except (ValueError, RuntimeError) as error:
        st.error(str(error))
    else:
        st.success("Record added.")
        st.dataframe([record], hide_index=True)


def customer_form():
    with st.form("customer"):
        name = st.text_input("Name")
        email = st.text_input("Email")
        city = st.text_input("City")
        submitted = st.form_submit_button("Add customer", type="primary")
    if submitted:
        save(db.add_customer, name, email, city)


def product_form():
    with st.form("product"):
        name = st.text_input("Product name")
        price = st.number_input("Price", min_value=0.01, max_value=1e9, value=100.00, step=1.00, format="%.2f")
        submitted = st.form_submit_button("Add product", type="primary")
    if submitted:
        save(db.add_product, name, price)


def sale_form():
    customers = {row["customer_id"]: f"{row['name']} ({row['email']})" for row in db.list_customers()}
    products = {row["product_id"]: f"{row['name']} ({row['price']})" for row in db.list_products()}
    if not (customers and products):
        st.info("Add a customer and a product first.")
        return
    with st.form("sale"):
        customer = st.selectbox("Customer", list(customers), format_func=customers.get)
        product = st.selectbox("Product", list(products), format_func=products.get)
        quantity = st.number_input("Quantity", min_value=1, max_value=100000, value=1, step=1)
        submitted = st.form_submit_button("Add sale", type="primary")
    if submitted:
        save(db.add_sale, customer, product, quantity)


def add_records():
    forms = {"Customer": customer_form, "Product": product_form, "Sale": sale_form}
    record_type = st.selectbox("Record type", list(forms))
    st.caption("A saved record cannot be changed or deleted.")
    forms[record_type]()


def browse_records():
    tables = {"customer": db.list_customers, "product": db.list_products, "sales": db.list_sales}
    with st.form("browse"):
        table = st.selectbox("Table", list(tables))
        search = st.text_input("Search (optional)")
        st.form_submit_button("Show records", type="primary")
    rows = tables[table](search)
    st.caption(f"Records: {len(rows)}")
    if rows:
        st.dataframe(rows, hide_index=True)
