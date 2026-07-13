import sqlite3
import pandas as pd

DB = "farm.db"


# ======================================
# SENSOR DATA
# ======================================

def save_sensor(timestamp, N, P, K, pH, temperature, humidity, moisture):

    conn = sqlite3.connect(DB)
    cur = conn.cursor()

    cur.execute("""
    INSERT INTO sensor_data
    (timestamp,N,P,K,pH,temperature,humidity,moisture)

    VALUES (?,?,?,?,?,?,?,?)

    """,(timestamp,N,P,K,pH,temperature,humidity,moisture))

    conn.commit()
    conn.close()


# ======================================
# WEATHER DATA
# ======================================

def save_weather(timestamp,temp,hum,rain,wind,condition):

    conn=sqlite3.connect(DB)
    cur=conn.cursor()

    cur.execute("""

    INSERT INTO weather_data

    (timestamp,temperature,humidity,rain_probability,wind_speed,weather_condition)

    VALUES(?,?,?,?,?,?)

    """,(timestamp,temp,hum,rain,wind,condition))

    conn.commit()
    conn.close()


# ======================================
# FUSION DATA
# ======================================

def save_fusion(

timestamp,

crop_name,

growth_stage,

weather_temperature,

rain_probability,

wind_speed,

fusion_decision,

reason,

confidence,

recommended_action,

fertility_score,

crop_health,

irrigation_required,

water_required,

alerts,

future_risk,

priority

):

    conn=sqlite3.connect(DB)

    cur=conn.cursor()

    cur.execute("""

    INSERT INTO fusion_data(

    timestamp,

    crop_name,

    growth_stage,

    weather_temperature,

    rain_probability,

    wind_speed,

    fusion_decision,

    reason,

    confidence,

    recommended_action,

    fertility_score,

    crop_health,

    irrigation_required,

    water_required,

    alerts,

    future_risk,

    priority

    )

    VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)

    """,(

    timestamp,

    crop_name,

    growth_stage,

    weather_temperature,

    rain_probability,

    wind_speed,

    fusion_decision,

    reason,

    confidence,

    recommended_action,

    fertility_score,

    crop_health,

    irrigation_required,

    water_required,

    alerts,

    future_risk,

    priority

    ))

    conn.commit()

    conn.close()

# ======================================
# GET LATEST SENSOR
# ======================================

def get_latest_sensor():

    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row

    cur = conn.cursor()

    cur.execute("""

    SELECT *

    FROM sensor_data

    ORDER BY id DESC

    LIMIT 1

    """)

    row = cur.fetchone()

    conn.close()

    if row is None:
        return None

    return dict(row)


# ======================================
# GET LATEST WEATHER
# ======================================

def get_latest_weather():

    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row

    cur = conn.cursor()

    cur.execute("""

        SELECT *

        FROM weather_data

        ORDER BY id DESC

        LIMIT 1

    """)

    row = cur.fetchone()

    conn.close()

    if row is None:
        return None

    return dict(row)


# ======================================
# GET CROP DATABASE
# ======================================

def get_crop_data(crop_name):

    crop = pd.read_excel("data/crop_database.xlsx")

    crop = crop[crop["Crop"] == crop_name]

    if crop.empty:
        return None

    return crop.iloc[0]
# ======================================
# AI DETECTION DATA
# ======================================

def save_ai_result(

    timestamp,

    crop,

    crop_confidence,

    disease,

    disease_confidence,

    severity,

    severity_level,

    crop_health,

    medicine,

    dosage,

    spray_interval,

    precautions,

    fertilizer,

    irrigation,

    priority,

    future_risk,

    capture_source,

    roi_path,

    mask_path,

    detection_image

):

    conn = sqlite3.connect(DB)

    cur = conn.cursor()

    cur.execute("""

    INSERT INTO ai_detection(

        timestamp,

        crop,

        crop_confidence,

        disease,

        disease_confidence,

        severity,

        severity_level,

        crop_health,

        medicine,

        dosage,

        spray_interval,

        precautions,

        fertilizer,

        irrigation,

        priority,

        future_risk,
        
        capture_source,
                
        roi_path,

        mask_path,

        detection_image

    )

    VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)

    """,(

        timestamp,

        crop,

        crop_confidence,

        disease,

        disease_confidence,

        severity,

        severity_level,

        crop_health,

        medicine,

        dosage,

        spray_interval,

        precautions,

        fertilizer,

        irrigation,

        priority,

        future_risk,

        capture_source,

        roi_path,

        mask_path,

        detection_image

    ))

    conn.commit()

    conn.close()


# ======================================
# GET LATEST AI DETECTION
# ======================================

def get_latest_ai_result():

    conn = sqlite3.connect(DB)

    conn.row_factory = sqlite3.Row

    cur = conn.cursor()

    cur.execute("""

        SELECT *

        FROM ai_detection

        WHERE capture_source='raspberry_camera'

        ORDER BY id DESC

        LIMIT 1

    """)

    row = cur.fetchone()

    conn.close()

    if row is None:

        return None

    return dict(row)