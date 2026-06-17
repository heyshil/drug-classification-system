import streamlit as st
import pandas as pd
import joblib

# ==========================
# Load Files
# ==========================
model = joblib.load("drugRF.joblib")
encoders = joblib.load("encoders.joblib")

# Optional: therapeutic class descriptions
try:
    therapie = pd.read_csv("therapie.csv")
except:
    therapie = None

# ==========================
# Page Design
# ==========================
st.set_page_config(page_title="Drug Classification System")

st.title("💊 Drug Therapeutic Class Predictor")
st.write("Enter a drug name and ATC code to predict its therapeutic class.")

# ==========================
# User Input
# ==========================
drug_name = st.text_input("Drug Name (DCI)", placeholder="Example: Lepirudin")

atc_code = st.text_input("ATC Code", placeholder="Example: B01AE02")

# ==========================
# Prediction
# ==========================
if st.button("Predict"):

    try:

        # Encode user inputs
        dci_encoded = encoders["DCI"].transform([drug_name])[0]
        atc_encoded = encoders["ATC"].transform([atc_code])[0]

        initiale_atc = encoders["initiale_ATC"].transform([atc_code[0]])[0]
        initiale_dci = encoders["initiale_DCI"].transform([drug_name[0]])[0]

        # Since niveau_3 and niveau_4 are required by model
        # derive them from ATC code

        niveau_3_text = atc_code[:4]
        niveau_4_text = atc_code[:5]

        niveau_3_encoded = encoders["niveau_3"].transform([niveau_3_text])[0]
        niveau_4_encoded = encoders["niveau_4"].transform([niveau_4_text])[0]

        sample = pd.DataFrame([[
            1,                      # id
            dci_encoded,            # DCI
            atc_encoded,            # ATC
            initiale_atc,           # initiale_ATC
            len(drug_name),         # Name_Length
            niveau_3_encoded,       # niveau_3
            niveau_4_encoded,       # niveau_4
            initiale_dci,           # initiale_DCI
            len(atc_code)           # Longueur_ATC
        ]], columns=[
            'id',
            'DCI',
            'ATC',
            'initiale_ATC',
            'Name_Length',
            'niveau_3',
            'niveau_4',
            'initiale_DCI',
            'Longueur_ATC'
        ])

        prediction = model.predict(sample)

        # Decode prediction
        predicted_class = encoders["niveau_2"].inverse_transform(prediction)[0]

        st.success(f"Predicted Therapeutic Class: {predicted_class}")

        # Show description if available
        if therapie is not None:

            possible_cols = therapie.columns.tolist()

            st.write("### Class Information")

            found = therapie[
                therapie.astype(str)
                .apply(lambda col: col.str.contains(str(predicted_class), case=False, na=False))
                .any(axis=1)
            ]

            if not found.empty:
                st.dataframe(found)

    except ValueError:
        st.error("Drug name or ATC code not found in the dataset.")

    except Exception as e:
        st.error(f"Error: {e}")