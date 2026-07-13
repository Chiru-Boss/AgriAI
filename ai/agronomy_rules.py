# ==========================================================
# AGRONOMY RULES
# AI Powered Crop Health Intelligence Platform
# ==========================================================

AGRONOMY_RULES = {

    # ======================================================
    # RICE
    # ======================================================

    ("Rice", "healthy"): {
        "medicine": "No medicine required",
        "fertilizer": "Recommended NPK",
        "irrigation": "Maintain normal irrigation",
        "priority": "LOW",
        "future_risk": "LOW",
        "weight": 0.0
    },

    ("Rice", "bacterial_blight"): {
        "medicine": "Copper-based bactericide",
        "fertilizer": "Balanced NPK fertilizer",
        "irrigation": "Avoid water stagnation",
        "priority": "HIGH",
        "future_risk": "HIGH",
        "weight": 1.0
    },

    ("Rice", "blast"): {
        "medicine": "Tricyclazole",
        "fertilizer": "Reduce excess Nitrogen",
        "irrigation": "Controlled irrigation",
        "priority": "HIGH",
        "future_risk": "HIGH",
        "weight": 1.0
    },

    ("Rice", "brown_spot"): {
        "medicine": "Propiconazole",
        "fertilizer": "Increase Potassium",
        "irrigation": "Maintain optimum moisture",
        "priority": "MEDIUM",
        "future_risk": "MEDIUM",
        "weight": 0.8
    },

    # ======================================================
    # TOMATO
    # ======================================================

    ("Tomato", "healthy"): {
        "medicine": "No medicine required",
        "fertilizer": "Recommended NPK",
        "irrigation": "Maintain normal irrigation",
        "priority": "LOW",
        "future_risk": "LOW",
        "weight": 0.0
    },

    ("Tomato", "bacterial_spot"): {
        "medicine": "Copper Oxychloride (2.5 g/L)",
        "fertilizer": "Balanced NPK",
        "irrigation": "Avoid overhead irrigation",
        "priority": "MEDIUM",
        "future_risk": "MEDIUM",
        "weight": 0.8
    },

    ("Tomato", "early_blight"): {
        "medicine": "Mancozeb",
        "fertilizer": "Potassium-rich fertilizer",
        "irrigation": "Morning irrigation",
        "priority": "HIGH",
        "future_risk": "HIGH",
        "weight": 1.0
    },

    ("Tomato", "late_blight"): {
        "medicine": "Metalaxyl + Mancozeb",
        "fertilizer": "Balanced fertilizer",
        "irrigation": "Avoid excessive irrigation",
        "priority": "CRITICAL",
        "future_risk": "VERY HIGH",
        "weight": 1.2
    },

    ("Tomato", "leaf_mold"): {
        "medicine": "Copper Fungicide",
        "fertilizer": "Balanced fertilizer",
        "irrigation": "Reduce humidity",
        "priority": "MEDIUM",
        "future_risk": "MEDIUM",
        "weight": 0.8
    },

    ("Tomato", "mosaic_virus"): {
        "medicine": "Remove infected plants",
        "fertilizer": "Micronutrients",
        "irrigation": "Normal",
        "priority": "CRITICAL",
        "future_risk": "VERY HIGH",
        "weight": 1.3
    },

    ("Tomato", "yellow_leaf_curl"): {
        "medicine": "Imidacloprid for whitefly control",
        "fertilizer": "Balanced fertilizer",
        "irrigation": "Normal",
        "priority": "CRITICAL",
        "future_risk": "VERY HIGH",
        "weight": 1.4
    },

    # ======================================================
    # POTATO
    # ======================================================

    ("Potato", "healthy"): {
        "medicine": "No medicine required",
        "fertilizer": "Recommended NPK",
        "irrigation": "Maintain normal irrigation",
        "priority": "LOW",
        "future_risk": "LOW",
        "weight": 0.0
    },

    ("Potato", "early_blight"): {
        "medicine": "Chlorothalonil",
        "fertilizer": "Potassium-rich fertilizer",
        "irrigation": "Morning irrigation",
        "priority": "HIGH",
        "future_risk": "HIGH",
        "weight": 1.0
    },

    ("Potato", "late_blight"): {
        "medicine": "Metalaxyl + Mancozeb",
        "fertilizer": "Balanced fertilizer",
        "irrigation": "Avoid excess irrigation",
        "priority": "CRITICAL",
        "future_risk": "VERY HIGH",
        "weight": 1.2
    },
    ("Potato", "virus"):{

        "medicine":"Remove infected plants",

        "dosage":"N/A",

        "spray_interval":"N/A",

        "fertilizer":"Balanced NPK",

        "irrigation":"Normal",

        "precautions":"Control aphids and use certified seed tubers",

        "priority":"CRITICAL",

        "future_risk":"VERY HIGH",

        "weight":1.4

    },
    # ======================================================
    # MAIZE
    # ======================================================

    ("Maize", "healthy"): {
        "medicine": "No medicine required",
        "fertilizer": "Recommended NPK",
        "irrigation": "Maintain normal irrigation",
        "priority": "LOW",
        "future_risk": "LOW",
        "weight": 0.0
    },

    ("Maize", "common_rust"): {
        "medicine": "Propiconazole",
        "fertilizer": "Balanced fertilizer",
        "irrigation": "Maintain normal irrigation",
        "priority": "MEDIUM",
        "future_risk": "MEDIUM",
        "weight": 0.8
    },

    ("Maize", "blight"): {
        "medicine": "Azoxystrobin",
        "fertilizer": "Balanced fertilizer",
        "irrigation": "Morning irrigation",
        "priority": "HIGH",
        "future_risk": "HIGH",
        "weight": 1.0
    },

    ("Maize", "grey_leaf_spot"): {
        "medicine": "Azoxystrobin + Propiconazole",
        "fertilizer": "Potassium-rich fertilizer",
        "irrigation": "Reduce leaf wetness",
        "priority": "HIGH",
        "future_risk": "HIGH",
        "weight": 1.0
    }

}