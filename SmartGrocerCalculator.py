import streamlit as st

# Title
st.title("🛒 The Smart Grocer Calculator")

# Prices
PRICE_RICE = 60   # per kg
PRICE_SUGAR = 45  # per kg
PRICE_OIL = 120   # per litre

# User inputs
st.header("Enter Quantities")
qty_rice = st.number_input("Rice (kg)", min_value=0.0, step=0.1)
qty_sugar = st.number_input("Sugar (kg)", min_value=0.0, step=0.1)
qty_oil = st.number_input("Oil (litre)", min_value=0.0, step=0.1)

# Calculate total
total_before_discount = (qty_rice * PRICE_RICE) + (qty_sugar * PRICE_SUGAR) + (qty_oil * PRICE_OIL)

# Apply discount if applicable
discount = 0
if total_before_discount > 500:
    discount = total_before_discount * 0.10

final_amount = total_before_discount - discount

# Display results
st.header("Bill Summary")
st.write(f"**Total before discount:** ₹{total_before_discount:.2f}")
st.write(f"**Discount applied:** ₹{discount:.2f}")

# Highlight the final amount with success
st.success(f"💰 Final amount to pay: ₹{final_amount:.2f}")