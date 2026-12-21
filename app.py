import streamlit as st
import pandas as pd
from datetime import date
from database import (
    initialize_db,
    add_transaction,
    get_transactions,
    delete_transaction,
    update_transaction
)
# Page configuration
st.set_page_config(
    page_title="Personal Expense Tracker",
    page_icon="💰",
    layout="wide"
)
initialize_db()
st.title("💰 Personal Expense Tracker")
categories = [
    "Food",
    "Shopping",
    "Travel",
    "Entertainment",
    "Bills",
    "Education",
    "Fitness",
    "Healthcare",
    "Other"
]
# Fetch transactions
data = get_transactions()
columns = [
    "ID", "Title", "Category",
    "Amount", "Type", "Date"
]
df = pd.DataFrame(data, columns=columns)
if not df.empty:
    
    income = df[df["Type"] == "Income"]["Amount"].sum()
    expenses = df[df["Type"] == "Expense"]["Amount"].sum()
else:
    income = 0
    expenses = 0
balance = income - expenses
# Dashboard metrics
st.subheader("Financial Overview")
col1, col2, col3 = st.columns(3)
col1.metric("Total Income", f"₹{income:,.2f}")
col2.metric("Total Expenses", f"₹{expenses:,.2f}")
col3.metric("Remaining Balance", f"₹{balance:,.2f}")

# Add transaction
st.subheader("➕ Add Transaction")
with st.form("transaction_form"):
    title = st.text_input("Transaction Name")
    col1, col2 = st.columns(2)
    with col1:
        transaction_type = st.selectbox(
            "Transaction Type",
            ["Expense", "Income"]
        )
        category = st.selectbox(
            "Category",
            categories
        )
    with col2:
        amount = st.number_input(
            "Amount (₹)",
            min_value=0.0,
            step=100.0
        )
        transaction_date = st.date_input(
            "Date",
            value=date.today()
        )
    submitted = st.form_submit_button("Add Transaction")
    if submitted:
        if not title.strip():
            st.error("Please enter a transaction name.")
        elif amount <= 0:
            st.error("Amount must be greater than zero.")
        else:
            add_transaction(
                title.strip(),
                category,
                amount,
                transaction_type,
                transaction_date.isoformat()
            )
            st.success("Transaction added successfully!")
            st.rerun()
# Transaction history
st.subheader("📋 Transaction History")
if df.empty:
    st.info("No transactions yet. Add your first transaction above.")
else:
    filter_type = st.selectbox(
        "Filter by transaction type",
        ["All", "Income", "Expense"]
    )
    if filter_type == "All":
        filtered_df = df
    else:
        filtered_df = df[df["Type"] == filter_type]
    st.dataframe(
        filtered_df,
        use_container_width=True,
        hide_index=True
    )
    # Delete transaction
    st.subheader("🗑️ Delete Transaction")
    transaction_ids = df["ID"].tolist()
    selected_id = st.selectbox(
        "Select transaction ID to delete",
        transaction_ids
    )
    if st.button("Delete Selected Transaction"):
        delete_transaction(selected_id)
        st.success("Transaction deleted!")
        st.rerun()
    # Edit transaction
    st.subheader("✏️ Edit Transaction")
    selected_edit_id = st.selectbox(
        "Select transaction to edit",
        transaction_ids,
        key="edit_transaction"
    )
    selected_row = df[df["ID"] == selected_edit_id].iloc[0]
    with st.form("edit_form"):
        edit_title = st.text_input(
            "Transaction Name",
            value=selected_row["Title"]
        )
        edit_category = st.selectbox(
            "Category",
            categories,
            index=categories.index(selected_row["Category"])
        )
        edit_type = st.selectbox(
            "Type",
            ["Expense", "Income"],
            index=["Expense", "Income"].index(
                selected_row["Type"]
            )
        )
        edit_amount = st.number_input(
            "Amount",
            min_value=0.0,
            value=float(selected_row["Amount"])
        )
        edit_date = st.date_input(
            "Date",
            value=date.fromisoformat(selected_row["Date"])
        )
        edit_submitted = st.form_submit_button("Save Changes")
        if edit_submitted:
            if not edit_title.strip() or edit_amount <= 0:
                st.error("Enter a valid name and amount.")
            else:
                update_transaction(
                    selected_edit_id,
                    edit_title.strip(),
                    edit_category,
                    edit_amount,
                    edit_type,
                    edit_date.isoformat()
                )
                st.success("Transaction updated!")
                st.rerun()