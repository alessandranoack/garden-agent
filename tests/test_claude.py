# Tests the Claude integration: sends plant and weather data and prints the watering advice.

import sys
sys.path.append(".")
from claude_client import get_watering_advice

plants = [
    {
        "name": "carrots",
        "watering_frequency_days": 2,
        "last_watered": "2026-05-13"
    },
    {
        "name": "leaf salad",
        "watering_frequency_days": 1,
        "last_watered": "2026-05-14"
    }
]

advice = get_watering_advice(plants, 10.3, 3.2)
print(advice)