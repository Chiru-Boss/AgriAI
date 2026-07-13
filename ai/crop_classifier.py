import tensorflow as tf
import numpy as np
import matplotlib.pyplot as plt

from tensorflow.keras.utils import load_img, img_to_array
from tensorflow.keras.applications import EfficientNetB3
from tensorflow.keras import layers, models

# ==========================================================
# DATA AUGMENTATION (Same as Training)
# ==========================================================

data_augmentation = tf.keras.Sequential([
    tf.keras.layers.RandomFlip("horizontal"),
    tf.keras.layers.RandomRotation(0.2),
    tf.keras.layers.RandomZoom(0.2)
])

# ==========================================================
# BUILD MODEL
# ==========================================================

base_model = EfficientNetB3(
    weights="imagenet",
    include_top=False,
    input_shape=(300, 300, 3)
)

base_model.trainable = False

model = models.Sequential([
    data_augmentation,
    base_model,
    layers.GlobalAveragePooling2D(),
    layers.Dropout(0.3),
    layers.Dense(4, activation="softmax")
])

# ==========================================================
# BUILD MODEL
# ==========================================================

dummy = np.zeros((1, 300, 300, 3))
model(dummy)

# ==========================================================
# LOAD TRAINED WEIGHTS
# ==========================================================

model.load_weights("models/classification/final_crop_weights.weights.h5")

print("\n========================================")
print("Crop Classification Model Loaded")
print("========================================")

# ==========================================================
# SETTINGS
# ==========================================================

class_names = [
    "Maize",
    "Potato",
    "Rice",
    "Tomato"
]

# Unknown Threshold
threshold = 80

# ==========================================================
# CROP PREDICTION
# ==========================================================

def predict_crop(image_path, show_image=False):

    # -------------------------
    # Load Image
    # -------------------------

    img = load_img(image_path, target_size=(300, 300))

    img_array = img_to_array(img)

    # IMPORTANT:
    # Keep exactly the same preprocessing
    # used during training.
    img_array = np.expand_dims(img_array, axis=0)

    # -------------------------
    # Prediction
    # -------------------------

    prediction = model.predict(img_array, verbose=0)

    confidence = float(np.max(prediction) * 100)

    crop = class_names[np.argmax(prediction)]

    if confidence < threshold:
        crop = "Unknown"

    # -------------------------
    # Display Image (Optional)
    # -------------------------

    if show_image:

        plt.figure(figsize=(5,5))

        plt.imshow(img)

        plt.title(f"{crop}\n{confidence:.2f}%")

        plt.axis("off")

        plt.show()

    # -------------------------
    # Return Result
    # -------------------------

    return {
        "crop": crop,
        "confidence": confidence
    }


# ==========================================================
# TEST
# ==========================================================

if __name__ == "__main__":

    IMAGE = "test_images/rice.jpg"

    result = predict_crop(
        IMAGE,
        show_image=True
    )

    print("\n========================================")
    print("CROP CLASSIFICATION RESULT")
    print("========================================")

    print(f"Crop       : {result['crop']}")
    print(f"Confidence : {result['confidence']:.2f}%")