import os
import time
import sys
import cv2

sys.path.append("/usr/lib/python3/dist-packages")

from picamera2 import Picamera2
from ai_detection import run_ai_detection

# =====================================
# CONFIGURATION
# =====================================

CAPTURE_FOLDER = "captures"
CAPTURE_NAME = "latest.jpg"
CAPTURE_INTERVAL = 2

os.makedirs(CAPTURE_FOLDER, exist_ok=True)

print("=" * 50)
print(" Raspberry Pi AI Camera Started ")
print("=" * 50)

# =====================================
# Initialize Camera
# =====================================

picam2 = Picamera2()

config = picam2.create_preview_configuration(
    main={"size": (1280, 720)}
)

picam2.configure(config)

picam2.start()

time.sleep(2)

# =====================================
# Main Loop
# =====================================

while True:

    # Capture frame from camera
    frame = picam2.capture_array()
    frame = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)
    # Save captured frame
    image_path = os.path.join(
        CAPTURE_FOLDER,
        CAPTURE_NAME
    )

    cv2.imwrite(image_path, frame)

    print("\nCaptured :", image_path)

    # Run AI
    try:

        result = run_ai_detection(
            image_path,
            capture_source="raspberry_camera"
        )

        print("\nAI Detection Completed\n")

        for k, v in result.items():
            print(f"{k:20}: {v}")

    except Exception as e:

        print("AI Error :", e)

    print(f"\nWaiting {CAPTURE_INTERVAL} seconds...\n")

    time.sleep(CAPTURE_INTERVAL)

# =====================================
# Cleanup
# =====================================

picam2.stop()

