import streamlit as st

st.set_page_config(page_title="⚖️ Unit Converter", page_icon="📏")

st.title("⚖️ Simple Unit Converter")
st.write("Convert kilograms to pounds and meters to feet instantly!")

st.divider()

# --- Weight Conversion (kg to lbs) ---
st.subheader("Weight Converter (Kilograms ↔ Pounds)")

kg = st.number_input("Enter weight in kilograms:", min_value=0.0, step=0.1)
if st.button("Convert to Pounds"):
    lbs = kg * 2.20462
    st.success(f"{kg} kg = {lbs:.2f} lbs")

st.divider()

# --- Length Conversion (meters to feet) ---
st.subheader("Length Converter (Meters ↔ Feet)")

meters = st.number_input("Enter length in meters:", min_value=0.0, step=0.1)
if st.button("Convert to Feet"):
    feet = meters * 3.28084
    st.success(f"{meters} meters = {feet:.2f} feet")

st.divider()

st.caption("Made with ❤️ using Streamlit on Hugging Face Spaces")
