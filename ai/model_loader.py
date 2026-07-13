from ultralytics import YOLO
import os

# ==========================================================
# LOAD ALL NCNN MODELS
# ==========================================================

MODEL_PATHS = {

    "Rice": "models/rice/best_ncnn_model",

    "Tomato": "models/tomato/best_ncnn_model",

    "Potato": "models/potato/best_ncnn_model",

    "Maize": "models/maize/best_ncnn_model"

}

loaded_models = {}


def load_detection_model(crop_name):

    if crop_name not in MODEL_PATHS:
        raise ValueError(f"No NCNN model found for {crop_name}")

    if crop_name in loaded_models:
        return loaded_models[crop_name]

    model_path = MODEL_PATHS[crop_name]

    if not os.path.exists(model_path):
        raise FileNotFoundError(model_path)

    print(f"\nLoading NCNN model for {crop_name}...")

    model = YOLO(model_path)

    loaded_models[crop_name] = model

    print(f"{crop_name} NCNN model loaded successfully.")

    return model


if __name__ == "__main__":

    model = load_detection_model("Rice")

    print("NCNN Model Loaded Successfully")