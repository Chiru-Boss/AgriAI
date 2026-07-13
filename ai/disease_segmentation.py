import os
import cv2
import numpy as np


def segment_disease(roi_path, show_result=True):

    image = cv2.imread(roi_path)

    if image is None:
        raise FileNotFoundError(roi_path)

    # ==========================================
    # Output folders
    # ==========================================

    os.makedirs("outputs/segmented", exist_ok=True)
    os.makedirs("outputs/enhanced", exist_ok=True)

    # ==========================================
    # Resize
    # ==========================================

    image = cv2.resize(image, (512, 512))

    # ==========================================
    # Noise Removal
    # ==========================================

    filtered = cv2.bilateralFilter(
        image,
        9,
        75,
        75
    )

    # ==========================================
    # LAB + CLAHE
    # ==========================================

    lab = cv2.cvtColor(filtered, cv2.COLOR_BGR2LAB)

    l, a, b = cv2.split(lab)

    clahe = cv2.createCLAHE(
        clipLimit=2.0,
        tileGridSize=(8,8)
    )

    l = clahe.apply(l)

    enhanced = cv2.merge((l,a,b))

    enhanced = cv2.cvtColor(
        enhanced,
        cv2.COLOR_LAB2BGR
    )

    # ==========================================
    # Save Enhanced Image
    # ==========================================

    filename = os.path.basename(roi_path)

    enhanced_path = os.path.join(
        "outputs",
        "enhanced",
        filename
    )

    cv2.imwrite(enhanced_path, enhanced)

    # ==========================================
    # HSV
    # ==========================================

    hsv = cv2.cvtColor(
        enhanced,
        cv2.COLOR_BGR2HSV
    )

    # ==========================================
    # Disease Color Range
    # ==========================================

    lower = np.array([5,40,20])

    upper = np.array([35,255,255])

    mask = cv2.inRange(
        hsv,
        lower,
        upper
    )

    # ==========================================
    # Morphology
    # ==========================================

    kernel = np.ones((5,5),np.uint8)

    mask = cv2.morphologyEx(
        mask,
        cv2.MORPH_OPEN,
        kernel
    )

    mask = cv2.morphologyEx(
        mask,
        cv2.MORPH_CLOSE,
        kernel
    )

    # ==========================================
    # Save Mask
    # ==========================================

    mask_name = filename.replace(".jpg","_mask.png")
    mask_name = mask_name.replace(".png","_mask.png")

    mask_path = os.path.join(
        "outputs",
        "segmented",
        mask_name
    )

    cv2.imwrite(mask_path, mask)

    # ==========================================
    # Pixel Statistics
    # ==========================================

    disease_pixels = cv2.countNonZero(mask)

    total_pixels = mask.shape[0] * mask.shape[1]

    # ==========================================
    # Display
    # ==========================================

    if show_result:

        cv2.imshow("ROI", image)

        cv2.imshow("Enhanced ROI", enhanced)

        cv2.imshow("Disease Mask", mask)

        cv2.waitKey(0)

        cv2.destroyAllWindows()

    # ==========================================
    # Console
    # ==========================================

    print("\n========================================")
    print("DISEASE SEGMENTATION")
    print("========================================")

    print(f"Enhanced Image : {enhanced_path}")
    print(f"Mask Image     : {mask_path}")
    print(f"Disease Pixels : {disease_pixels}")
    print(f"Total Pixels   : {total_pixels}")

    # ==========================================
    # Return
    # ==========================================

    return {

        "mask_path": mask_path,

        "enhanced_path": enhanced_path,

        "disease_pixels": disease_pixels,

        "total_pixels": total_pixels

    }


# ==========================================================
# TEST
# ==========================================================

if __name__ == "__main__":

    result = segment_disease(
        "outputs/roi/rice_ROI.jpg",
        show_result=True
    )

    print("\n========================================")
    print("RETURNED DATA")
    print("========================================")

    print(result)