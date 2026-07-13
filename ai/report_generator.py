def print_report(

    crop_result,
    disease_result,
    severity_result,
    recommendation

):

    print("\n")

    print("="*60)
    print(" AI POWERED CROP HEALTH INTELLIGENCE PLATFORM ")
    print("="*60)

    print()

    print(f"Crop               : {crop_result['crop']}")
    print(f"Crop Confidence    : {crop_result['confidence']:.2f} %")

    print()

    print(f"Disease            : {disease_result['disease']}")
    print(f"Detection Score    : {disease_result['confidence']:.2f} %")

    print()

    print(f"Severity           : {severity_result['severity']:.2f} %")
    print(f"Severity Level     : {severity_result['severity_level']}")

    print()

    print(f"Crop Health        : {recommendation['crop_health']} %")

    print()

    print(f"Priority           : {recommendation['priority']}")
    print(f"Future Risk        : {recommendation['future_risk']}")

    print()

    print(f"Medicine           : {recommendation['medicine']}")

    print()

    print(f"Fertilizer         : {recommendation['fertilizer']}")

    print()

    print(f"Irrigation         : {recommendation['irrigation']}")

    print()

    print(f"ROI Image          : {disease_result['roi_path']}")

    print(f"Mask Image         : {severity_result['mask_path']}")

    print(f"Detection Image    : {disease_result['detection_image']}")

    print()

    print("="*60)
    print(" Prediction Completed Successfully ")
    print("="*60)