import sqlite3

conn = sqlite3.connect("farm.db")

cursor = conn.cursor()

# ===========================
# Sensor Table
# ===========================

cursor.execute("""
CREATE TABLE IF NOT EXISTS sensor_data(

id INTEGER PRIMARY KEY AUTOINCREMENT,

timestamp TEXT,

N INTEGER,

P INTEGER,

K INTEGER,

pH REAL,

temperature REAL,

humidity REAL,

moisture REAL

)
""")

# ===========================
# Weather Table
# ===========================

cursor.execute("""
CREATE TABLE IF NOT EXISTS weather_data(

id INTEGER PRIMARY KEY AUTOINCREMENT,

timestamp TEXT,

temperature REAL,

humidity REAL,

rain_probability INTEGER,

wind_speed INTEGER,

weather_condition TEXT

)
""")

# ===========================
# Fusion Table
# ===========================

cursor.execute("""
CREATE TABLE IF NOT EXISTS fusion_data(

id INTEGER PRIMARY KEY AUTOINCREMENT,

timestamp TEXT,

crop_name TEXT,

growth_stage TEXT,

weather_temperature REAL,

rain_probability INTEGER,

wind_speed INTEGER,

fusion_decision TEXT,

reason TEXT,

confidence INTEGER,

recommended_action TEXT,

fertility_score INTEGER,

crop_health INTEGER,

irrigation_required TEXT,

water_required REAL,

alerts TEXT,

future_risk TEXT,

priority TEXT

)
""")

# ===========================
# AI Detection Table
# ===========================

cursor.execute("""
CREATE TABLE IF NOT EXISTS ai_detection(

id INTEGER PRIMARY KEY AUTOINCREMENT,

timestamp TEXT,

crop TEXT,

crop_confidence REAL,

disease TEXT,

disease_confidence REAL,

severity REAL,

severity_level TEXT,

crop_health REAL,

medicine TEXT,

dosage TEXT,

spray_interval TEXT,

precautions TEXT,
               
fertilizer TEXT,

irrigation TEXT,

priority TEXT,

future_risk TEXT,
               
capture_source TEXT,

roi_path TEXT,

mask_path TEXT,

detection_image TEXT

)
""")

conn.commit()

conn.close()

print("Database Created Successfully")