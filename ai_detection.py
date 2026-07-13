import os
import warnings
import logging
from datetime import datetime
from modules.database_manager import save_ai_result
import time

# Hide TensorFlow warnings
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"
os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"

warnings.filterwarnings("ignore")
logging.getLogger("tensorflow").setLevel(logging.ERROR)

"""
=========================================================
AgriFusion AI Detection Controller
=========================================================

Runs the complete AI pipeline and returns one
unified result dictionary.

This is the ONLY entry point for AI inference.

"""

from ai.crop_classifier import predict_crop
from ai.disease_detector import detect_disease
from ai.disease_segmentation import segment_disease
from ai.severity_estimator import estimate_severity
from ai.recommendation_engine import get_recommendation


def run_ai_detection(
    image_path,
    capture_source="manual_upload",
    save_to_database=True
):
    pipeline_start = time.time()
    """
    Complete AI Pipeline

    Parameters
    ----------
    image_path : str

    Returns
    -------
    dict
    """

    # -----------------------------------------
    # Stage 1 : Crop Classification
    # -----------------------------------------
    start = time.time()

    crop_result = predict_crop(
        image_path,
        show_image=False
    )
    print(f"Crop Classification : {time.time()-start:.2f} sec")
    if crop_result["crop"] == "Unknown":

        save_ai_result(

            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),

            "Unknown",          # crop
            0,                  # crop confidence
            "Unknown",          # disease
            0,                  # disease confidence
            0,                  # severity
            "None",             # severity level
            0,                  # crop health
            "-",                # medicine
            "-",                # dosage
            "-",                # spray interval
            "Crop not detected.",
            "-",
            "-",
            "LOW",
            "LOW",
            capture_source,
            "",
            "",
            ""

        )

        return {

            "status": False,

            "message": "Crop could not be identified."

        }

    # -----------------------------------------
    # Stage 2 : Disease Detection
    # -----------------------------------------
    start = time.time()

    disease_result = detect_disease(

        image_path,

        crop_result["crop"],

        show_result=False

    )

    print(f"Disease Detection : {time.time()-start:.2f} sec")
    if disease_result["roi_path"] is None:

        return {

            "status": False,

            "message": "No disease detected.",

            "crop": crop_result["crop"]

        }

    # -----------------------------------------
    # Stage 3 : Segmentation
    # -----------------------------------------
    start = time.time()

    segmentation_result = segment_disease(

        disease_result["roi_path"],

        show_result=False

    )


    print(f"Segmentation : {time.time()-start:.2f} sec")
    # -----------------------------------------
    # Stage 4 : Severity
    # -----------------------------------------
    start = time.time()

    severity_result = estimate_severity(

        segmentation_result["mask_path"]

    )
    print(f"Severity Estimation : {time.time()-start:.2f} sec")

    # -----------------------------------------
    # Stage 5 : Recommendation
    # -----------------------------------------

    recommendation = get_recommendation(

        crop_result["crop"],

        disease_result["disease"],

        severity_result["severity"]

    )

    # -----------------------------------------
    # Final Dictionary
    # -----------------------------------------

    result = {

        "status": True,

        "crop": crop_result["crop"],

        "crop_confidence": crop_result["confidence"],

        "disease": disease_result["disease"],

        "disease_confidence": disease_result["confidence"],

        "severity": severity_result["severity"],

        "severity_level": severity_result["severity_level"],

        "crop_health": recommendation["crop_health"],

        "medicine": recommendation["medicine"],

        "dosage": recommendation["dosage"],

        "spray_interval": recommendation["spray_interval"],

        "precautions": recommendation["precautions"],

        "fertilizer": recommendation["fertilizer"],

        "irrigation": recommendation["irrigation"],

        "priority": recommendation["priority"],

        "future_risk": recommendation["future_risk"],

        "roi_path": disease_result["roi_path"],

        "mask_path": segmentation_result["mask_path"],

        "detection_image": disease_result["detection_image"]

    }

     # -----------------------------------------
    # Save AI Result into SQLite
    # -----------------------------------------

    save_ai_result(

        datetime.now().strftime("%Y-%m-%d %H:%M:%S"),

        result["crop"],

        result["crop_confidence"],

        result["disease"],

        result["disease_confidence"],

        result["severity"],

        result["severity_level"],

        result["crop_health"],

        result["medicine"],

        result["dosage"],

        result["spray_interval"],

        result["precautions"],

        result["fertilizer"],

        result["irrigation"],

        result["priority"],

        result["future_risk"],

        capture_source,

        result["roi_path"],

        result["mask_path"],

        result["detection_image"]

    )
    print(f"\nTOTAL AI Pipeline : {time.time()-pipeline_start:.2f} sec\n")
    return result

if __name__ == "__main__":

    image = input("Enter image path: ")

    result = run_ai_detection(image)

    print()

    for key, value in result.items():

        print(f"{key:20}: {value}")