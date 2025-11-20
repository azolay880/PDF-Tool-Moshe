import re

def extract_tabu_data(text_path):
    with open(text_path, "r", encoding="utf-8") as f:
        text = f.read()

    patterns = {
        "owner_name": r"(?<=בעלים[: ]).+",
        "parcel_number": r"(?<=גוש[: ]).+",
        "lot_number": r"(?<=חלקה[: ]).+",
        "property_type": r"(?<=סוג נכס[: ]).+"
    }

    data = {}
    for key, pattern in patterns.items():
        match = re.search(pattern, text)
        data[key] = match.group(0).strip() if match else ""

    return data
