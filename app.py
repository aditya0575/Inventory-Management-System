import streamlit as st
import pandas as pd
import os

FILE = "inventory.csv"
COLUMNS = ["Product ID", "Product Name", "Quantity", "Price"]

def load_data():
    if os.path.exists(FILE):
        return pd.read_csv(FILE)
    return pd.DataFrame(columns=COLUMNS)

def save_data(data):
    data.to_csv(FILE, index=False)

st.set_page_config(page_title="Inventory Management System", page_icon="📦")
st.title("Inventory Management System")
st.write("Add, update, delete and track your products.")

data = load_data()

st.subheader("Add Product")
with st.form("add_product"):
    pid = st.text_input("Product ID")
    name = st.text_input("Product Name")
    qty = st.number_input("Quantity", min_value=0, step=1)
    price = st.number_input("Price", min_value=0.0, step=1.0)
    submitted = st.form_submit_button("Add Product")

if submitted:
    if not pid.strip() or not name.strip():
        st.error("Enter both Product ID and Product Name.")
    elif pid in data["Product ID"].astype(str).values:
        st.error("This Product ID already exists.")
    else:
        new_row = pd.DataFrame([[pid, name, int(qty), float(price)]], columns=COLUMNS)
        data = pd.concat([data, new_row], ignore_index=True)
        save_data(data)
        st.success("Product added successfully.")
        st.rerun()

st.subheader("Inventory")
data = load_data()
st.dataframe(data, use_container_width=True)

if not data.empty:
    st.subheader("Update or Delete Product")
    selected = st.selectbox("Select Product ID", data["Product ID"].astype(str).tolist())
    row = data[data["Product ID"].astype(str) == selected].iloc[0]

    col1, col2 = st.columns(2)
    with col1:
        new_qty = st.number_input("New Quantity", min_value=0, value=int(row["Quantity"]), step=1)
        if st.button("Update Quantity"):
            data.loc[data["Product ID"].astype(str) == selected, "Quantity"] = new_qty
            save_data(data)
            st.success("Quantity updated.")
            st.rerun()
    with col2:
        st.write(" ")
        if st.button("Delete Product"):
            data = data[data["Product ID"].astype(str) != selected]
            save_data(data)
            st.success("Product deleted.")
            st.rerun()

st.subheader("Stock Summary")
data = load_data()
if data.empty:
    st.info("No products added yet.")
else:
    st.metric("Total Products", len(data))
    st.metric("Total Stock Units", int(data["Quantity"].sum()))
    st.metric("Inventory Value", f"₹{(data['Quantity'] * data['Price']).sum():,.2f}")
