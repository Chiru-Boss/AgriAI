import cv2


def estimate_severity(mask_path):
    """
    Estimate disease severity from a binary mask.

    Args:
        mask_path (str): Path to the binary mask image.

    Returns:
        dict: Severity analysis results.
    """

    # ==========================================
    # Read Mask
    # ==========================================

    mask = cv2.imread(mask_path, cv2.IMREAD_GRAYSCALE)

    if mask is None:
        raise FileNotFoundError(
            f"Mask image not found:\n{mask_path}"
        )

    # ==========================================
    # Convert to Binary
    # ==========================================

    _, mask = cv2.threshold(
        mask,
        127,
        255,
        cv2.THRESH_BINARY
    )

    # ==========================================
    # Pixel Count
    # ==========================================

    disease_pixels = cv2.countNonZero(mask)

    total_pixels = mask.shape[0] * mask.shape[1]

    if total_pixels == 0:
        severity = 0.0
    else:
        severity = (disease_pixels / total_pixels) * 100

    # ==========================================
    # Severity Level
    # ==========================================

    if severity < 5:
        level = "Healthy"

    elif severity < 20:
        level = "Mild"

    elif severity < 40:
        level = "Moderate"

    elif severity < 60:
        level = "Severe"

    else:
        level = "Critical"

    # ==========================================
    # Result Dictionary
    # ==========================================

    result = {

        "mask_path": mask_path,

        "disease_pixels": disease_pixels,

        "total_pixels": total_pixels,

        "severity": round(severity, 2),

        "severity_level": level

    }

    # ==========================================
    # Console Output
    # ==========================================

    print("\n========================================")
    print("        SEVERITY ESTIMATION")
    print("========================================")

    print(f"Mask Path        : {result['mask_path']}")
    print(f"Disease Pixels   : {result['disease_pixels']}")
    print(f"Total Pixels     : {result['total_pixels']}")
    print(f"Severity         : {result['severity']} %")
    print(f"Severity Level   : {result['severity_level']}")

    print("========================================")

    return result


# ==========================================================
# TEST
# ==========================================================

if __name__ == "__main__":

    result = estimate_severity(
        "outputs/segmented/rice_ROI_mask.png"
    )

    print("\nReturned Dictionary:\n")
    print(result)