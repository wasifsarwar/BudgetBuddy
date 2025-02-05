
import streamlit as st
import pandas as pd
from utils import format_currency, validate_number
from datetime import datetime, date

# Page configuration
st.set_page_config(
    page_title="Biweekly Budget Tracker",
    page_icon="💰",
    layout="wide"
)

# Initialize session state
if 'bills' not in st.session_state:
    st.session_state.bills = {
        'Citi - Costco': 0.0,
        'Discover - Sornali': 0.0,
        'Amazon - Chase': 0.0,
        'Apple - Goldman Sachs': 0.0,
        'Nordstrom': 0.0,
        'Amex - Delta': 0.0,
        'Amex - Ammu': 0.0,
        'Discover - Ammu': 0.0,
        'Citi - Sornali': 0.0,
        'US-Bank': 0.0,
        'Apartment APS Bill': 0.0,
        'Savings': 0.0,
        'Verizon': 0.0,
        'Xfinity': 0.0,
        'Care Credit': 0.0,
        'Inspired Dentistry': 0.0,
        'Cox': 0.0,
        'Subaru': 0.0,
        'Insurance': 0.0,
        'Rent': 0.0,
        'Shannon Sessions': 0.0,
        'Dr Sur Sessions': 0.0,
        'Dr Malak Sessions': 0.0,
        'Tesla (lease + FSD)': 0.0
    }

# Custom CSS
st.markdown("""
    <style>
    .main {
        padding: 2rem;
    }
    .stAlert {
        margin-top: 1rem;
    }
    .row-widget.stButton {
        text-align: center;
    }
    div[data-testid="stForm"] {
        background-color: #f8f9fa;
        padding: 1.5rem;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    </style>
""", unsafe_allow_html=True)

# Header
st.title("💰 Biweekly Budget Tracker")
st.markdown("---")

# Create columns for main inputs
col1, col2, col3 = st.columns(3)

with col1:
    st.subheader("Biweekly Income")
    income_input = st.text_input("Biweekly Income", value="0")
    valid_income, income = validate_number(income_input)
    if not valid_income and income_input != "0":
        st.error("Please enter a valid income amount")

with col2:
    st.subheader("Current Balance")
    balance_input = st.text_input("Current Bank Balance", value="0")
    valid_balance, balance = validate_number(balance_input)
    if not valid_balance and balance_input != "0":
        st.error("Please enter a valid balance amount")

# Date Selection
col4, col5 = st.columns(2)
with col4:
    start_date = st.date_input("Start Date", min_value=date.today())
with col5:
    end_date = st.date_input("End Date", min_value=start_date)

with col3:
    st.subheader("Financial Summary")
    total_bills = sum(st.session_state.bills.values())
    biweekly_income = income / 2 if valid_income else 0

    st.metric("Total Bills", format_currency(total_bills), delta=-total_bills)
    st.metric("Biweekly Income", format_currency(biweekly_income), delta=biweekly_income)
    st.metric("Bank Balance", format_currency(balance))
    remaining = income + balance - total_bills
    st.metric("Remaining Balance", format_currency(remaining), 
              delta=remaining, delta_color="normal")

# Bills Section
st.markdown("---")
st.header("Biweekly Bills")

# Create a form for bill inputs
with st.form("bill_form"):
    col1, col2 = st.columns(2)

    categories = list(st.session_state.bills.keys())
    half = len(categories) // 2

    with col1:
        for category in categories[:half]:
            bill_input = st.text_input(
                category,
                value=format_currency(st.session_state.bills[category]).replace("$", "")
            )
            valid_bill, bill_amount = validate_number(bill_input)
            if valid_bill:
                st.session_state.bills[category] = bill_amount
            elif bill_input != "0":
                st.error(f"Please enter a valid amount for {category}")

    with col2:
        for category in categories[half:]:
            bill_input = st.text_input(
                category,
                value=format_currency(st.session_state.bills[category]).replace("$", "")
            )
            valid_bill, bill_amount = validate_number(bill_input)
            if valid_bill:
                st.session_state.bills[category] = bill_amount
            elif bill_input != "0":
                st.error(f"Please enter a valid amount for {category}")

    submitted = st.form_submit_button("Update Bills")

# Display breakdown
st.markdown("---")
st.subheader("Expense Breakdown")

df = pd.DataFrame({
    'Category': st.session_state.bills.keys(),
    'Amount': st.session_state.bills.values()
})
df['Percentage'] = (df['Amount'] / df['Amount'].sum() * 100).round(1)

st.dataframe(
    df.style.format({
        'Amount': lambda x: format_currency(x),
        'Percentage': lambda x: f"{x:.1f}%"
    }),
    hide_index=True
)

st.bar_chart(df.set_index('Category')['Amount'])

st.markdown("---")
st.markdown("""
    <div style='text-align: center; color: #666;'>
        💡 Tip: Enter your biweekly income and bills to track your budget for the selected period.
    </div>
""", unsafe_allow_html=True)
