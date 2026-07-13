import os
import cv2

from ai.model_loader import load_detection_model
from ai.roi_extractor import extract_best_roi

# ==========================================================
# DISPLAY NAME MAPPING
# ==========================================================

DISPLAY_NAMES = {

    # ---------------- Rice ----------------

    "healthy": "Healthy",
    "brownspot": "Brown Spot",
    "blast": "Blast",
    "bacterialblight": "Bacterial Blight",

    # ---------------- Tomato ----------------

    "Healthy": "Healthy",
    "Bacterial Spot": "Bacterial Spot",
    "Early Blight": "Early Blight",
    "Late Blight": "Late Blight",
    "Leaf Mold": "Leaf Mold",
    "Mosaic Virus": "Mosaic Virus",
    "Yellow Leaf Curl": "Yellow Leaf Curl",

    # ---------------- Potato ----------------

    "Potato___healthy": "Healthy",
    "Potato___early_blight": "Early Blight",
    "Potato___late_blight": "Late Blight",

    # ---------------- Maize ----------------

    "Common Rust": "Common Rust",
    "Blight": "Blight",
    "Grey Leaf Spot": "Grey Leaf Spot",
    "Healthy": "Healthy"
}


# ==========================================================
# DISEASE DETECTION
# ==========================================================

def detect_disease(image_path, crop_name, show_result=True):

    print("\n========================================")
    print("DISEASE DETECTION")
    print("========================================")

    print(f"Crop : {crop_name}")

    # -------------------------------------------------

    model = load_detection_model(crop_name)

    results = model.predict(

        source=image_path,

        conf=0.30,

        save=False,

        verbose=False

    )

    result = results[0]

    image = cv2.imread(image_path)

    if image is None:
        raise FileNotFoundError(image_path)

    if len(result.boxes) == 0:

        print("\nNo Disease Detected.")

        return {

            "disease": "Healthy",

            "confidence": 0,

            "roi_path": None,

            "detection_image": None

        }

    names = model.names

    os.makedirs("outputs/detections", exist_ok=True)

    # -------------------------------------------------
    # Highest Confidence Detection
    # -------------------------------------------------

    best_box = max(result.boxes, key=lambda b: float(b.conf[0]))

    cls = int(best_box.cls[0])

    raw_disease = names[cls]

    disease = DISPLAY_NAMES.get(raw_disease, raw_disease)

    confidence = float(best_box.conf[0]) * 100

    x1, y1, x2, y2 = map(int, best_box.xyxy[0])

    print(f"Disease      : {disease}")

    print(f"Confidence   : {confidence:.2f}%")

    # -------------------------------------------------

    cv2.rectangle(

        image,

        (x1, y1),

        (x2, y2),

        (0,255,0),

        2

    )

    cv2.putText(

        image,

        f"{disease} ({confidence:.1f}%)",

        (x1, y1-10),

        cv2.FONT_HERSHEY_SIMPLEX,

        0.7,

        (0,255,0),

        2

    )

    # -------------------------------------------------

    filename = os.path.basename(image_path)

    detection_path = os.path.join(

        "outputs",

        "detections",

        filename

    )

    cv2.imwrite(detection_path, image)

    print("\nDetection Image Saved")

    print(detection_path)

    # -------------------------------------------------

    roi_path = extract_best_roi(results, image_path)

    print("\nROI Saved")

    print(roi_path)

    # -------------------------------------------------

    if show_result:

        cv2.imshow("Disease Detection", image)

        cv2.waitKey(0)

        cv2.destroyAllWindows()

    # -------------------------------------------------

    return {

        "raw_disease": raw_disease,

        "disease": disease,

        "confidence": confidence,

        "roi_path": roi_path,

        "detection_image": detection_path

    }


# ==========================================================
# TEST
# ==========================================================

if __name__ == "__main__":

    IMAGE = "test_images2/rice.png"

    CROP = "Rice"

    result = detect_disease(

        IMAGE,

        CROP,

        show_result=True

    )

    print("\n========================================")

    print("RETURNED DATA")

    print("========================================")

    for key, value in result.items():

        print(f"{key:18}: {value}")