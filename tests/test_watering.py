# Tests the watering logic: days since last watered and whether a plant needs water today.

import sys
sys.path.append("..")
from watering import needs_watering, days_since_watered

plant = {
    "name": "carrots",
    "watering_frequency_days": 2,
    "last_watered": "2026-05-13"
}

print("Days since watered:", days_since_watered(plant["last_watered"]))
print("Needs watering:", needs_watering(plant, 3.2))