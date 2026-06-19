def get_health_advice(symptom):
    if symptom.lower() == "fever":
        return "Drink plenty of water and take rest."
    elif symptom.lower() == "cold":
        return "Stay warm and drink warm fluids."
    else:
        return "Please consult a doctor for proper advice."