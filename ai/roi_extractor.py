import os
import cv2


def extract_best_roi(results, image_path):
    """
    Extract the ROI with the highest confidence score.
    """

    image = cv2.imread(image_path)

    if image is None:
        raise FileNotFoundError(image_path)

    output_folder = "outputs/roi"

    os.makedirs(output_folder, exist_ok=True)

    result = results[0]

    if len(result.boxes) == 0:
        print("No ROI found.")
        return None

    # -------------------------
    # Highest confidence box
    # -------------------------

    best_box = None
    best_conf = -1

    for box in result.boxes:

        conf = float(box.conf[0])

        if conf > best_conf:

            best_conf = conf

            best_box = box

    x1, y1, x2, y2 = map(int, best_box.xyxy[0])

    roi = image[y1:y2, x1:x2]

    filename = os.path.splitext(os.path.basename(image_path))[0]

    roi_path = os.path.join(output_folder, f"{filename}_ROI.jpg")

    cv2.imwrite(roi_path, roi)

    print(f"\nROI Saved Successfully")

    print(f"Confidence : {best_conf*100:.2f}%")

    print(f"Saved At : {roi_path}")

    return roi_path


# ==========================================================
# TEST
# ==========================================================

if __name__ == "__main__":

    from ai.model_loader import load_detection_model

    image = "test_images/rice.jpg"

    model = load_detection_model("Rice")

    results = model.predict(image, verbose=False)

    extract_best_roi(results, image)