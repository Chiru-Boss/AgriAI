from ai.agronomy_rules import AGRONOMY_RULES
from ai.disease_mapper import DISEASE_MAP

def get_recommendation(crop, disease, severity):

    # ---------------------------------------
    # Default recommendation
    # ---------------------------------------

    default = {

        "medicine": "Consult Agricultural Officer",

        "dosage": "N/A",

        "spray_interval": "N/A",

        "fertilizer": "Balanced NPK",

        "irrigation": "Maintain optimum irrigation",

        "precautions": "Monitor crop regularly.",

        "priority": "MEDIUM",

        "future_risk": "UNKNOWN",

        "weight": 1.0

    }

    # ---------------------------------------
    # Read recommendation
    # ---------------------------------------
    normalized_disease = DISEASE_MAP.get(disease, disease)
    data = AGRONOMY_RULES.get((crop, normalized_disease), default)

    # ---------------------------------------
    # Crop Health
    # ---------------------------------------

    crop_health = max(
        0,
        round(100 - severity * data["weight"], 2)
    )

    # ---------------------------------------
    # Severity Level
    # ---------------------------------------

    if severity <= 10:

        severity_level = "Healthy"

    elif severity <= 25:

        severity_level = "Mild"

    elif severity <= 50:

        severity_level = "Moderate"

    elif severity <= 75:

        severity_level = "Severe"

    else:

        severity_level = "Critical"

    # ---------------------------------------
    # Recommendation
    # ---------------------------------------

    result = {

        "crop": crop,

        "disease": disease,

        "severity": round(severity, 2),

        "severity_level": severity_level,

        "crop_health": crop_health,

        "medicine": data["medicine"],

        "dosage": data.get("dosage", "N/A"),

        "spray_interval": data.get("spray_interval", "N/A"),

        "fertilizer": data["fertilizer"],

        "irrigation": data["irrigation"],

        "precautions": data.get(
            "precautions",
            "Monitor crop regularly."
        ),

        "priority": data["priority"],

        "future_risk": data["future_risk"],

    }

    return result


# =========================================================
# TEST
# =========================================================

if __name__ == "__main__":

    result = get_recommendation(

        crop="Rice",

        disease="Brown Spot",

        severity=36.42

    )

    print("\n========================================")
    print("RECOMMENDATION REPORT")
    print("========================================\n")

    for key, value in result.items():

        print(f"{key:18}: {value}")