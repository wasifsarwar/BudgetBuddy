import streamlit as st
import pandas as pd
from utils import format_currency, validate_number

# Page configuration
st.set_page_config(
    page_title="Budget Tracker",
    page_icon="💰",
    layout="wide"
)

# Initialize session state
if 'bills' not in st.session_state:
    st.session_state.bills = {
        'Citi - Costco': 0.0,
        'Discover - somail': 0.0,
        'Amazon - Chase': 0.0,
        'Apple - Jennifer': 0.0,
        'Nordstrom': 0.0,
        'Amex - Delta': 0.0,
        'Amex-Home': 0.0,
        'Discover - Home': 0.0,
        'Citi': 0.0,
        'US BANK': 0.0,
        'APT BILLS': 0.0,
        'SAVINGS': 0.0,
        'Aflmly 122': 0.0,
        'Care Credit': 0.0,
        'Inspired Dentistry': 0.0,
        'Cox': 0.0,
        'Shannon': 0.0,
        'RENT': 0.0,
        'Malak': 0.0,
        'Dr Sur': 0.0,
        'Verizon': 0.0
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
st.title("💰 Budget Tracker")
st.markdown("---")

# Create three columns for main inputs
col1, col2, col3 = st.columns(3)

with col1:
    st.subheader("Income")
    income_input = st.text_input("Monthly Income", value="0")
    valid_income, income = validate_number(income_input)
    if not valid_income and income_input != "0":
        st.error("Please enter a valid income amount")

with col2:
    st.subheader("Current Balance")
    balance_input = st.text_input("Current Bank Balance", value="0")
    valid_balance, balance = validate_number(balance_input)
    if not valid_balance and balance_input != "0":
        st.error("Please enter a valid balance amount")

with col3:
    st.subheader("Financial Summary")
    total_bills = sum(st.session_state.bills.values())
    
    # Display metrics with delta indicators
    st.metric("Total Bills", format_currency(total_bills), delta=-total_bills)
    st.metric("Current Income", format_currency(income), delta=income)
    st.metric("Bank Balance", format_currency(balance))
    remaining = income + balance - total_bills
    st.metric("Remaining Balance", format_currency(remaining), 
              delta=remaining, delta_color="normal")

# Bills Section
st.markdown("---")
st.header("Monthly Bills")

# Create a form for bill inputs
with st.form("bill_form"):
    # Create two columns for bill categories
    col1, col2 = st.columns(2)
    
    # Distribute bill categories across columns
    categories = list(st.session_state.bills.keys())
    half = len(categories) // 2
    
    # First column of bills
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
    
    # Second column of bills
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

    # Submit button
    submitted = st.form_submit_button("Update Bills")

# Display breakdown of expenses
st.markdown("---")
st.subheader("Expense Breakdown")

# Create a DataFrame for the breakdown
df = pd.DataFrame({
    'Category': st.session_state.bills.keys(),
    'Amount': st.session_state.bills.values()
})
df['Percentage'] = (df['Amount'] / df['Amount'].sum() * 100).round(1)

# Display the breakdown as a table
st.dataframe(
    df.style.format({
        'Amount': lambda x: format_currency(x),
        'Percentage': lambda x: f"{x:.1f}%"
    }),
    hide_index=True
)

# Create a bar chart of expenses
st.bar_chart(df.set_index('Category')['Amount'])

# Footer with information
st.markdown("---")
st.markdown("""
    <div style='text-align: center; color: #666;'>
        💡 Tip: Enter your income, current balance, and bills to automatically calculate your remaining balance.
    </div>
""", unsafe_allow_html=True)
