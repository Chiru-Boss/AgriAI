from flask import Flask, render_template
import sqlite3
import json
import pandas as pd
from flask import request
from flask import jsonify
from flask import redirect
from flask import url_for
from flask import send_file
import os
from werkzeug.utils import secure_filename

from ai_detection import run_ai_detection
import cv2
import threading
import time
import sys

sys.path.append("/usr/lib/python3/dist-packages")
from picamera2 import Picamera2

from flask import Response

picam2 = Picamera2()

config = picam2.create_preview_configuration(
    main={"size": (640,480)}
)

picam2.configure(config)
picam2.start()

time.sleep(2)

latest_frame = None
latest_result = None

app = Flask(__name__)
CAPTURE_FOLDER = "captures"

os.makedirs(CAPTURE_FOLDER, exist_ok=True)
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

    ai = conn.execute(
        "SELECT * FROM ai_detection ORDER BY id DESC LIMIT 1"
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

    if ai is None:
        ai = {
            "disease": "Waiting...",
            "severity": 0,
            "medicine": "-",
            "fertilizer": "-",
            "priority": "-",
            "future_risk": "-"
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

        "dashboard_v4_ready.html",

        sensor=sensor,

        weather=weather,

        fusion=fusion,

        ai=ai,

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

    ai = conn.execute(
    "SELECT * FROM ai_detection ORDER BY id DESC LIMIT 1"
    ).fetchone()

    conn.close()

    if sensor is None or weather is None or fusion is None or ai is None:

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

        "crop": ai["crop"],
        
        "decision": ai["disease"],

        "priority": ai["priority"],

        "severity": ai["severity"],

        "medicine": ai["medicine"],

        "fertilizer": ai["fertilizer"],

        "future_risk": ai["future_risk"]

    }

@app.route("/ai-analysis")
def ai_analysis():

    return render_template("ai_analysis.html")

@app.route("/history")
def history():

    conn = sqlite3.connect("farm.db")

    conn.row_factory = sqlite3.Row

    history = conn.execute("""

    SELECT

    timestamp,

    crop_name,

    crop_health,

    fusion_decision,

    priority,

    future_risk

    FROM fusion_data

    ORDER BY id DESC

    LIMIT 100

    """).fetchall()

    conn.close()

    return render_template(

        "history.html",

        history=history

    )

@app.route("/settings")
def settings():

    return render_template("settings.html")

def generate_frames():

    global latest_frame

    while True:

        frame = picam2.capture_array()

        frame = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)

        latest_frame = frame.copy()

        _, buffer = cv2.imencode(".jpg", frame)

        yield (
            b'--frame\r\n'
            b'Content-Type: image/jpeg\r\n\r\n'
            + buffer.tobytes() +
            b'\r\n'
        )

        time.sleep(0.03)
        
def ai_loop():

    global latest_result

    while True:

        if latest_frame is not None:

            cv2.imwrite(
                "captures/latest.jpg",
                latest_frame
            )

            latest_result = run_ai_detection(
                "captures/latest.jpg",
                capture_source="raspberry_camera"
            )

        time.sleep(30)
        
@app.route("/video_feed")
def video_feed():

    return Response(
        generate_frames(),
        mimetype="multipart/x-mixed-replace; boundary=frame"
    )

@app.route("/upload-analysis", methods=["POST"])
def upload_analysis():

    file = request.files["image"]

    filename = secure_filename(file.filename)

    path = os.path.join(
        app.config["UPLOAD_FOLDER"],
        filename
    )

    file.save(path)

    result = run_ai_detection(
        path,
        capture_source="manual_upload",
        save_to_database=False
    )

    return jsonify(result)
    
if __name__ == "__main__":

    threading.Thread(
        target=ai_loop,
        daemon=True
    ).start()

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=False
    )