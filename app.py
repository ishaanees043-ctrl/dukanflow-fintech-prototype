import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="DukaanFlow", page_icon="💳", layout="wide")

st.title("DukaanFlow")
st.subheader("Simple QR payments and digital khata for Pakistan's small shops")
st.caption("An educational prototype demonstrating a digital payments and wallet business model.")

st.warning("Disclaimer: This is an educational prototype using simulated data. It is not a real wallet, does not move money, and is not financial advice.")

tab1, tab2, tab3 = st.tabs(["Merchant Dashboard", "Revenue Simulator", "Sample Transactions"])

with tab1:
    st.header("Merchant payment overview")
    c1, c2, c3 = st.columns(3)
    c1.metric("Simulated monthly sales", "PKR 250,000")
    c2.metric("Digital payment share", "35%")
    c3.metric("Digital transactions", "175")
    st.write("DukaanFlow helps a small shop accept digital payments through a QR code and keep a simple record of sales.")
    st.info("Prototype journey: Create merchant profile → display QR → customer pays through a supported payment partner → payment confirmation is recorded → merchant views sales and daily summary.")

with tab2:
    st.header("Estimate merchant activity and platform revenue")
    st.write("Change the inputs to see how digital payment activity affects the merchant's estimated costs and DukaanFlow's revenue.")
    col1, col2 = st.columns(2)
    with col1:
        monthly_sales = st.number_input("Total monthly shop sales (PKR)", min_value=1000, max_value=10000000, value=250000, step=5000)
        digital_share = st.slider("Share of sales received digitally (%)", min_value=0, max_value=100, value=35)
        average_ticket = st.number_input("Average digital transaction (PKR)", min_value=50, max_value=100000, value=500, step=50)
    with col2:
        merchant_fee = st.slider("Merchant service fee (%)", min_value=0.0, max_value=2.0, value=0.4, step=0.1)
        monthly_subscription = st.number_input("Monthly merchant subscription (PKR)", min_value=0, max_value=5000, value=299, step=50)
        processing_cost = st.slider("Estimated processing cost (%)", min_value=0.0, max_value=1.5, value=0.15, step=0.05)

    digital_value = monthly_sales * digital_share / 100
    transaction_count = int(digital_value / average_ticket) if average_ticket else 0
    transaction_revenue = digital_value * merchant_fee / 100
    total_revenue = transaction_revenue + monthly_subscription
    processing_expense = digital_value * processing_cost / 100
    estimated_contribution = total_revenue - processing_expense

    st.subheader("Monthly estimate")
    a, b, c, d = st.columns(4)
    a.metric("Digital payment value", f"PKR {digital_value:,.0f}")
    b.metric("Estimated transactions", f"{transaction_count:,}")
    c.metric("DukaanFlow revenue", f"PKR {total_revenue:,.0f}")
    d.metric("Contribution before other costs", f"PKR {estimated_contribution:,.0f}")

    chart_data = pd.DataFrame({
        "Item": ["Transaction fee revenue", "Subscription revenue", "Processing expense", "Contribution"],
        "PKR": [transaction_revenue, monthly_subscription, processing_expense, estimated_contribution]
    })
    st.bar_chart(chart_data.set_index("Item"))
    st.caption("Assumptions are illustrative only. Actual fees, taxes, partner charges and operating costs would depend on commercial agreements and regulation.")

with tab3:
    st.header("Illustrative transaction ledger")
    data = pd.DataFrame([
        {"Date": "2026-12-01", "Reference": "DF-1001", "Type": "QR sale", "Amount (PKR)": 1200, "Status": "Successful"},
        {"Date": "2026-12-01", "Reference": "DF-1002", "Type": "QR sale", "Amount (PKR)": 750, "Status": "Successful"},
        {"Date": "2026-12-02", "Reference": "DF-1003", "Type": "QR sale", "Amount (PKR)": 2100, "Status": "Successful"},
        {"Date": "2026-12-02", "Reference": "DF-1004", "Type": "Refund", "Amount (PKR)": -500, "Status": "Processed"},
        {"Date": "2026-12-03", "Reference": "DF-1005", "Type": "QR sale", "Amount (PKR)": 950, "Status": "Successful"},
    ])
    st.dataframe(data, use_container_width=True, hide_index=True)
    st.metric("Net sample sales", f"PKR {data['Amount (PKR)'].sum():,.0f}")
    st.write("All rows are fictional sample records. No real customer or payment information is used.")
