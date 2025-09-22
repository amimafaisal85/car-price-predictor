import streamlit as st
import pandas as pd
import pickle

# Full-screen car and garage image background for 3K resolution, modern readable fonts/colors
page_bg = """
<style>
body, [data-testid="stAppViewContainer"] {
    background: url('https://images.unsplash.com/photo-1503736334956-4c8f8e92946d?auto=format&fit=crop&w=3072&q=80') no-repeat center center fixed !important;
    background-size: cover !important;
    font-family: 'Segoe UI', 'Roboto', 'Arial', sans-serif !important;
    color: #fff !important;
}
h1, .stApp h1, .stMarkdown h1 {
    color: #fff !important;
    background: linear-gradient(90deg, #fff 0%, #FF8C00 100%);
    border-radius: 32px;
    padding: 18px 48px 18px 48px;
    margin-top: 40px;
    margin-bottom: 40px;
    font-size: 2.4rem;
    font-weight: 900 !important;
    letter-spacing: 2px;
    text-align: center;
    box-shadow: 0 6px 32px 0 #0007, 0 2px 8px #FF8C0033;
    text-shadow: 0 2px 12px #FF8C00cc, 0 1px 0 #fff;
    width: fit-content;
    margin-left: auto;
    margin-right: auto;
    border: 3px solid #FF8C00;
    transition: font-size 0.3s, box-shadow 0.3s;
}
label, .stTextInput label, .stSelectbox label, .stNumberInput label {
    color: #fff !important;
    font-size: 1.1rem;
    font-weight: 600;
    text-shadow: 0 1px 8px #000a;
}
.stTextInput input, .stNumberInput input, .stSelectbox div[role="button"] {
    background: rgba(0,0,0,0.45) !important;
    color: #fff !important;
    border: 1.5px solid #fff2;
    border-radius: 8px;
    font-size: 1.1rem;
    font-weight: 500;
    box-shadow: 0 2px 8px #0004;
}
.stButton>button {
    background: linear-gradient(90deg, #FFD600 0%, #FF8C00 100%) !important;
    color: #232526 !important;
    font-weight: 700;
    font-size: 1.2rem;
    border: none;
    border-radius: 8px;
    box-shadow: 0 2px 8px #0006;
    padding: 0.6em 2.2em;
    margin-top: 18px;
    transition: background 0.2s, color 0.2s;
}
.stButton>button:hover {
    background: linear-gradient(90deg, #FF8C00 0%, #FFD600 100%) !important;
    color: #fff !important;
}
.stSuccess, .stAlert, .stError {
    background: rgba(0,0,0,0.7) !important;
    color: #FFD600 !important;
    font-weight: 700;
    border-radius: 10px;
    font-size: 1.1rem;
    text-shadow: 0 1px 8px #000a;
}
</style>
"""
st.markdown(page_bg, unsafe_allow_html=True)

# Load the trained model
try:
    with open('lasso_regression_model.pkl', 'rb') as file:
        lass_reg_model = pickle.load(file)
except FileNotFoundError:
    st.error("Model file 'lasso_regression_model.pkl' not found. Please make sure the model is saved.")
    st.stop()

# Title of the web app
st.title("Car Price Predictor")

# Get input from the user
year = st.number_input("Enter the manufacturing year of the car:", min_value=1900, max_value=2024, value=2015)
present_price = st.number_input("Enter the current selling price (in Lakhs):", min_value=0.0, value=10.0)
kms_driven = st.number_input("Enter the number of kilometers driven:", min_value=0, value=50000)

fuel_type = st.selectbox("Select the fuel type:", ['Petrol', 'Diesel', 'CNG'])
seller_type = st.selectbox("Select the seller type:", ['Dealer', 'Individual'])
transmission = st.selectbox("Select the transmission type:", ['Manual', 'Automatic'])

owner = st.number_input("Enter the number of previous owners (0 for first owner):", min_value=0, value=0)

# Mapping categorical inputs to numerical values
fuel_type_map = {'Petrol':0, 'Diesel':1, 'CNG':2}
seller_type_map = {'Dealer':0, 'Individual':1}
transmission_map = {'Manual':0, 'Automatic':1}

fuel_type_encoded = fuel_type_map[fuel_type]
seller_type_encoded = seller_type_map[seller_type]
transmission_encoded = transmission_map[transmission]

# Create a DataFrame from the input
input_data = pd.DataFrame(
    [[year, present_price, kms_driven, fuel_type_encoded, seller_type_encoded, transmission_encoded, owner]],
    columns=['Year', 'Present_Price', 'Kms_Driven', 'Fuel_Type', 'Seller_Type', 'Transmission', 'Owner']
)

# Predict the selling price
if st.button("Predict Price"):
    predicted_price = lass_reg_model.predict(input_data)
    st.success(f"💰 Predicted Selling Price: {predicted_price[0]:.2f} Lakhs")
