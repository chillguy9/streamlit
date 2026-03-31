import streamlit as st
import requests

# ---------------- CONFIG ----------------
API_URL = "https://fast-api-czmg.onrender.com/predict"   # change after deployment

st.set_page_config(
    page_title="Insurance Price Predictor",
    page_icon="💰",
    layout="centered"
)

# ---------------- CUSTOM STYLE ----------------
st.markdown("""
    <style>
        .main {
            background-color: #f5f7fa;
        }
        .title {
            text-align: center;
            font-size: 40px;
            font-weight: bold;
            color: #4CAF50;
        }
        .sub {
            text-align: center;
            color: gray;
            margin-bottom: 20px;
        }
        .result-box {
            padding: 20px;
            border-radius: 10px;
            background-color: #e8f5e9;
            text-align: center;
            margin-top: 20px;
        }
    </style>
""", unsafe_allow_html=True)

# ---------------- TITLE ----------------
st.markdown('<div class="title">💰 Insurance Price Predictor</div>', unsafe_allow_html=True)
st.markdown('<div class="sub">Enter your details to estimate insurance charges</div>', unsafe_allow_html=True)

# ---------------- FORM ----------------
with st.form("prediction_form"):
    col1, col2 = st.columns(2)

    with col1:
        age = st.number_input("Age", min_value=1, max_value=120, value=25)
        sex = st.selectbox("Sex", ["male", "female"])
        bmi = st.number_input("BMI", min_value=10.0, max_value=50.0, value=22.5)

    with col2:
        children = st.number_input("Children", min_value=0, max_value=10, value=0)
        smoker = st.selectbox("Smoker", ["yes", "no"])
        region = st.selectbox("Region", ["northeast", "northwest", "southeast", "southwest"])

    submit = st.form_submit_button("🔍 Predict")

# ---------------- API CALL ----------------
if submit:
    data = {
        "age": age,
        "sex": sex,
        "bmi": bmi,
        "children": children,
        "smoker": smoker,
        "region": region
    }

    try:
        with st.spinner("Calculating prediction..."):
            response = requests.post(API_URL, json=data)

        if response.status_code == 200:
            result = response.json()

            charges = result["prediction"]["estimated_charges"]
            category = result["prediction"]["category"]

           # ---------------- RESULT DISPLAY ----------------
            st.markdown(f"""
                <style>
                    .result-card {{
                        background: linear-gradient(135deg, #1f2937, #111827);
                        padding: 30px;
                        border-radius: 15px;
                        text-align: center;
                        margin-top: 25px;
                        box-shadow: 0px 4px 20px rgba(0,0,0,0.4);
                    }}
                    .result-title {{
                        font-size: 22px;
                        color: #9ca3af;
                    }}
                    .result-amount {{
                        font-size: 42px;
                        font-weight: bold;
                        color: #22c55e;
                        margin: 10px 0;
                    }}
                    .result-category {{
                        font-size: 18px;
                        color: #e5e7eb;
                    }}
                </style>

                <div class="result-card">
                    <div class="result-title">💰 Estimated Charges</div>
                    <div class="result-amount">₹ {charges}</div>
                    <div class="result-category">Category: {category}</div>
                </div>
            """, unsafe_allow_html=True)
            # Optional: show input summary
            with st.expander("📊 Input Summary"):
                st.json(result["input_summary"])

        else:
            st.error(f"API Error: {response.text}")

    except Exception as e:
        st.error(f"Error connecting to API: {e}")