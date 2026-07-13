import pandas as pd
import time
from datetime import datetime
import os

from modules.fusion_ai import (
    disease_risk,
    water_stress,
    nutrient_stress,
    weather_risk,
    overall_risk,
    risk_level
)

from modules.database_manager import (
    get_latest_sensor,
    get_latest_weather,
    get_latest_ai_result,
    get_crop_data,
    save_fusion
)
print("Fusion Engine Started...")



# =============================
# FUNCTIONS
# =============================

def calculate_field_status(crop_health):

    if crop_health >= 80:
        return "GOOD"

    elif crop_health >= 60:
        return "MODERATE"

    else:
        return "POOR"
    

def calculate_irrigation(disease_score, water_score, rain):

    if disease_score >= 80:

        return "NO", 0

    elif rain >= 70:

        return "NO", 0

    elif water_score >= 60:

        return "YES", 20

    elif water_score >= 30:

        return "YES", 10

    else:

        return "NO", 0


while True:

    # -----------------------------
    # Read Latest Data
    # -----------------------------

    sensor = get_latest_sensor()
    weather = get_latest_weather()
    ai = get_latest_ai_result()

    if sensor is None:
        print("Waiting for sensor data...")
        time.sleep(2)
        continue

    if weather is None:
        print("Waiting for weather data...")
        time.sleep(2)
        continue

    if ai is None:
        print("Waiting for AI detection...")
        time.sleep(2)
        continue

    if ai["crop"] == "Unknown":
        print("Waiting for crop detection...")
        time.sleep(2)
        continue

    crop = get_crop_data(ai["crop"])

    if crop is None:
        print(f"No crop database entry found for {ai['crop']}")
        time.sleep(2)
        continue

    # -----------------------------
    # Sensor Values
    # -----------------------------
    moisture = sensor["moisture"]
    temperature = sensor["temperature"]
    humidity = sensor["humidity"]

    nitrogen = sensor["N"]
    phosphorus = sensor["P"]
    potassium = sensor["K"]

    # -----------------------------
    # Weather Values
    # -----------------------------
    weather_temp = weather["temperature"]
    rain = weather["rain_probability"]
    wind = weather["wind_speed"]

    # -----------------------------
    # AI Detection
    # -----------------------------

    disease = ai["disease"]

    severity = ai["severity"]

    ai_crop_health = ai["crop_health"]

    medicine = ai["medicine"]

    fertilizer_ai = ai["fertilizer"]

    priority_ai = ai["priority"]

    future_risk_ai = ai["future_risk"]

    # -----------------------------
    # Crop Information
    # -----------------------------
    crop_name = ai["crop"]
    growth_stage = crop["Growth Stage"]

    # -----------------------------
    # AI Fusion Logic
    # -----------------------------

    # -----------------------------
    # Intelligent Risk Analysis
    # -----------------------------

    disease_score = disease_risk(
        disease,
        severity,
        humidity
    )

    water_score = water_stress(
        moisture,
        crop["Ideal Moisture Min"],
        crop["Ideal Moisture Max"]
    )

    nutrient_score = nutrient_stress(
        nitrogen,
        phosphorus,
        potassium,
        crop
    )

    weather_score = weather_risk(
        weather_temp,
        humidity,
        rain,
        wind,
        crop
    )

    risk_score = overall_risk(
        disease_score,
        water_score,
        nutrient_score,
        weather_score
    )

    priority = risk_level(risk_score)

    # -----------------------------
    # Overall Crop Health
    # -----------------------------

    crop_health = max(0, round(100 - risk_score))

    irrigation_required, water_required = calculate_irrigation(
        disease_score,
        water_score,
        rain
    )

    # -----------------------------
    # AI Alert Engine
    # -----------------------------

    alerts = []

    if moisture < crop["Ideal Moisture Min"]:
        alerts.append("LOW_MOISTURE")

    if nitrogen < crop["Nitrogen Min"]:
        alerts.append("LOW_NITROGEN")

    if phosphorus < crop["Phosphorus Min"]:
        alerts.append("LOW_PHOSPHORUS")

    if potassium < crop["Potassium Min"]:
        alerts.append("LOW_POTASSIUM")

    if rain >= 70:
        alerts.append("RAIN_EXPECTED")

    if crop_health < 60:
        alerts.append("LOW_CROP_HEALTH")

    if len(alerts) == 0:
        alerts.append("NO_ALERT")

    alert_string = " | ".join(alerts)

    # -----------------------------
    # Future Risk Prediction
    # -----------------------------

    future_score = 0

    future_score += disease_score * 0.4
    future_score += weather_score * 0.3
    future_score += water_score * 0.2
    future_score += nutrient_score * 0.1

    if future_score >= 75:
        future_risk = "HIGH"

    elif future_score >= 45:
        future_risk = "MEDIUM"

    else:
        future_risk = "LOW"

    
    # -----------------------------
    # AI Recommendation Engine
    # -----------------------------

    decision_reasons = []

    # Disease has highest priority
    if disease_score >= 80:
        decision = "Immediate Disease Treatment"
        decision_reasons.append("Severe disease detected.")
        decision_reasons.append(f"Disease Risk : {disease_score}")

    elif disease_score >= 50:
        decision = "Treat Disease Soon"
        decision_reasons.append("Moderate disease detected.")

    # Water
    elif water_score >= 60:

        if rain >= 70:

            decision = "Delay Irrigation"
            decision_reasons.append("Rain expected.")
            decision_reasons.append("Natural rainfall will provide water.")

        else:

            decision = "Start Irrigation"
            decision_reasons.append("Soil moisture below ideal.")

    # Nutrients
    elif nutrient_score >= 50:

        if rain >= 70:

            decision = "Delay Fertilizer"
            decision_reasons.append("Rain may wash away fertilizer.")

        else:

            decision = "Apply Fertilizer"
            decision_reasons.append("Nutrient deficiency detected.")

    else:

        decision = "Continue Monitoring"
        decision_reasons.append("All parameters are within acceptable limits.")

    reason = " | ".join(decision_reasons)

    # -----------------------------
    # Confidence Engine
    # -----------------------------

    confidence = 100

    # Reduce confidence if many problems exist

    if future_risk == "HIGH":
        confidence -= 15

    if priority == "CRITICAL":
        confidence -= 10

    if nutrient_score > 50:
        confidence -= 10

    if weather_score < 70:
        confidence -= 10

    if crop_health < 60:
        confidence -= 15

    confidence = max(50, confidence)


    # -----------------------------
    # Save Fusion Output
    # -----------------------------
    save_fusion(

        datetime.now().strftime("%Y-%m-%d %H:%M:%S"),

        crop_name,

        growth_stage,

        weather_temp,

        rain,

        wind,

        decision,

        reason,

        confidence,

        decision,

        nutrient_score,

        crop_health,

        irrigation_required,

        water_required,

        alert_string,

        future_risk,

        priority

    )


    print("\n========== FUSION REPORT ==========")

    print(f"Crop            : {crop_name}")
    print(f"Disease         : {disease}")

    print(f"Disease Risk    : {disease_score}")
    print(f"Water Stress    : {water_score}")
    print(f"Nutrient Stress : {nutrient_score}")
    print(f"Weather Risk    : {weather_score}")

    print(f"Overall Risk    : {risk_score}")

    print(f"Crop Health     : {crop_health}%")

    print(f"Priority        : {priority}")

    print(f"Decision        : {decision}")

    print(f"Reason          : {reason}")

    print(f"Confidence      : {confidence}%")

    print("====================================")

    time.sleep(2)