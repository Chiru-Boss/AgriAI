"""
==========================================
AgriFusion Intelligent Decision Engine
Version 2.0
==========================================
"""

# -------------------------------
# Disease Risk
# -------------------------------

def disease_risk(disease, severity, humidity):

    if disease.lower() == "healthy":
        risk = 0

    elif severity < 20:
        risk = 20

    elif severity < 40:
        risk = 40

    elif severity < 60:
        risk = 65

    elif severity < 80:
        risk = 85

    else:
        risk = 100

    # High humidity spreads fungal disease
    if humidity > 80:
        risk = min(100, risk + 10)

    return risk


# -------------------------------
# Water Stress
# -------------------------------

def water_stress(moisture, ideal_min, ideal_max):

    if moisture < ideal_min:

        diff = ideal_min - moisture
        return min(100, diff * 2)

    elif moisture > ideal_max:

        diff = moisture - ideal_max
        return min(100, diff)

    return 0


# -------------------------------
# Nutrient Stress
# -------------------------------

def nutrient_stress(n, p, k, crop):

    score = 0

    if n < crop["Nitrogen Min"]:
        score += 35

    if p < crop["Phosphorus Min"]:
        score += 30

    if k < crop["Potassium Min"]:
        score += 35

    return min(100, score)


# -------------------------------
# Weather Risk
# -------------------------------

def weather_risk(temp, humidity, rain, wind, crop):

    risk = 0

    if rain > 70:
        risk += 40

    if temp > crop["Ideal Temperature Max"]:
        risk += 25

    if humidity > crop["Ideal Humidity Max"]:
        risk += 20

    if wind > 20:
        risk += 15

    return min(100, risk)


# -------------------------------
# Overall Risk
# -------------------------------

def overall_risk(
    disease,
    water,
    nutrient,
    weather
):

    return round(
        disease * 0.40 +
        water * 0.25 +
        nutrient * 0.20 +
        weather * 0.15,
        2
    )


# -------------------------------
# Risk Level
# -------------------------------

def risk_level(score):

    if score < 20:
        return "LOW"

    elif score < 40:
        return "MEDIUM"

    elif score < 60:
        return "HIGH"

    elif score < 80:
        return "VERY HIGH"

    return "CRITICAL"
