import serial
import time
from datetime import datetime
from modules.database_manager import save_sensor
from modules.dht_reader import read_dht
from modules.npk_reader import read_npk

# ==========================
# SERIAL CONFIGURATION
# ==========================

PORT = "/dev/ttyUSB0"
BAUDRATE = 115200

print("Connecting to ESP32...")

ser = serial.Serial(PORT, BAUDRATE, timeout=1)

time.sleep(3)

ser.reset_input_buffer()

print("Connected Successfully!")

# ==========================
# MAIN LOOP
# ==========================

while True:

    try:

        if ser.in_waiting:
            line = ser.readline().decode().strip()
        else:
            continue

        if not line:
            continue

        moisture = int(line)
        print("RAW :", repr(line))
        print("MOISTURE :", moisture)

        # -----------------------------
        # Read DHT22
        # -----------------------------

        dht = read_dht()

        temperature = dht["temperature"]
        humidity = dht["humidity"]

        # -----------------------------
        # Read NPK Sensor
        # -----------------------------

        npk = read_npk()

        N = npk["N"]
        P = npk["P"]
        K = npk["K"]

        # -----------------------------
        # Fixed pH (Future Sensor)
        # -----------------------------

        pH = 6.8

        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        # -----------------------------
        # Save into SQLite
        # -----------------------------

        save_sensor(

            timestamp,

            N,

            P,

            K,

            pH,

            temperature,

            humidity,

            moisture

        )

        print("------------------------------------")

        print(f"Time : {timestamp}")

        print(f"NPK : {N} {P} {K}")

        print(f"pH : {pH}")

        print(f"Temp : {temperature}")

        print(f"Humidity : {humidity}")

        print(f"Moisture : {moisture}")

    except Exception as e:

        print(e)

    time.sleep(0.2)