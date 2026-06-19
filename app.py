import streamlit as st
st.set_page_config(
    page_title="HealthLens",
    page_icon="🩺",
    layout="wide"
)

st.title("🩺 HealthLens")
st.subheader("AI-Powered Symptom & Wellness Tracker")

name = st.text_input("Enter Your Name")

age = st.number_input(
    "Enter Age",
    min_value=1,
    max_value=120,
    value=25
)

symptom = st.selectbox(
    "Select Symptom",
    [
        "Fever",
        "Headache",
        "Cough",
        "Cold",
        "Stomach Pain",
        "Fatigue"
    ]
)

if st.button("Analyze"):
    st.success(f"Hello {name}")

    if symptom == "Fever":
        st.write("Possible causes: Viral Infection, Flu")
        st.write("Recommendation: Stay hydrated and monitor temperature.")

    elif symptom == "Headache":
        st.write("Possible causes: Stress, Dehydration")
        st.write("Recommendation: Rest and drink water.")

    elif symptom == "Cough":
        st.write("Possible causes: Cold, Allergy")
        st.write("Recommendation: Warm fluids and rest.")

    elif symptom == "Cold":
        st.write("Possible causes: Common Cold")
        st.write("Recommendation: Adequate rest and hydration.")

    elif symptom == "Stomach Pain":
        st.write("Possible causes: Indigestion")
        st.write("Recommendation: Light meals and hydration.")

    elif symptom == "Fatigue":
        st.write("Possible causes: Lack of sleep, Stress")
        st.write("Recommendation: Proper sleep and nutrition.")

st.divider()

st.info(
    "Disclaimer: This application is for educational purposes only and is not a medical diagnosis tool."
)
