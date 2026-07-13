from flask import Flask, render_template
import sqlite3
import json
import pandas as pd
from flask import request
from flask import jsonify
from flask import redirect
from flask import url_for

import os
from werkzeug.utils import secure_filename

from ai_detection import run_ai_detection


app = Flask(__name__)

UPLOAD_FOLDER = "uploads"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

@app.route("/")
def home():

    conn = sqlite3.connect("farm.db")
    conn.row_factory = sqlite3.Row

    sensor = conn.execute(
        "SELECT * FROM sensor_data ORDER BY id DESC LIMIT 1"
    ).fetchone()

    weather = conn.execute(
        "SELECT * FROM weather_data ORDER BY id DESC LIMIT 1"
    ).fetchone()

    fusion = conn.execute(
        "SELECT * FROM fusion_data ORDER BY id DESC LIMIT 1"
    ).fetchone()

    conn.close()
    if sensor is None:
        sensor = {
            "moisture": 0,
            "temperature": 0,
            "humidity": 0
        }

    if weather is None:
        weather = {
            "rain_probability": 0
        }

    if fusion is None:
        fusion = {
            "crop_health": 0,
            "fusion_decision": "Waiting...",
            "priority": "-",
            "water_required": 0
        }
    conn = sqlite3.connect("farm.db")

    history = pd.read_sql("""

    SELECT timestamp,
        moisture

    FROM sensor_data

    ORDER BY id DESC

    LIMIT 20

    """, conn)

    conn.close()

    history = history.iloc[::-1]

    history = history.tail(20)

    labels = history["timestamp"].astype(str).tolist()

    values = history["moisture"].tolist()

    return render_template(

        "dashboard_v3.html",

        sensor=sensor,

        weather=weather,

        fusion=fusion,
        labels=json.dumps(labels),
        values=json.dumps(values)

    )

@app.route("/live-data")
def live_data():

    conn = sqlite3.connect("farm.db")
    conn.row_factory = sqlite3.Row
    
    sensor = conn.execute(
        "SELECT * FROM sensor_data ORDER BY id DESC LIMIT 1"
    ).fetchone()

    weather = conn.execute(
        "SELECT * FROM weather_data ORDER BY id DESC LIMIT 1"
    ).fetchone()

    fusion = conn.execute(
        "SELECT * FROM fusion_data ORDER BY id DESC LIMIT 1"
    ).fetchone()

    conn.close()

    if sensor is None or weather is None or fusion is None:

        return {
            "status": False,
            "message": "Waiting for live data..."
        }

    print("Sensor ID :", sensor["id"])
    print("Fusion ID :", fusion["id"])
    print("Moisture  :", sensor["moisture"])
    print("Health    :", fusion["crop_health"])
    print("----------------")

    return {

        "status": True,

        "moisture": int(sensor["moisture"]),

        "temperature": int(sensor["temperature"]),

        "humidity": int(sensor["humidity"]),

        "rain": int(weather["rain_probability"]),

        "crop_health": int(fusion["crop_health"]),

        "decision": fusion["fusion_decision"],

        "priority": fusion["priority"]

    }

@app.route("/ai-analysis")
def ai_analysis():

    return render_template("ai_analysis.html")

@app.route("/history")
def history():

    return render_template("history.html")

@app.route("/settings")
def settings():

    return render_template("settings.html")


if __name__ == "__main__":

    app.run(debug=False, use_reloader=False)