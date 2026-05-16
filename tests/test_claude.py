# Tests the Claude integration: sends plant and weather data and prints the watering advice.

import sys
sys.path.append(".")
from claude_client import get_watering_advice_and_update_dates

# Scenario 1: Heavy rain, no watering needed
print("--- Scenario 1: Heavy rain ---")
plants = [
    {"name": "carrots", "watering_frequency_days": 2, "last_watered": "2026-05-13"},
    {"name": "leaf salad", "watering_frequency_days": 1, "last_watered": "2026-05-14"}
]
plants_to_water, advice = get_watering_advice_and_update_dates(plants, 10.3, 15.0)
print("Plants to water:", plants_to_water)
print("Advice:", advice)

# Scenario 2: No rain, plants overdue
print("\n--- Scenario 2: No rain, overdue ---")
plants = [
    {"name": "carrots", "watering_frequency_days": 2, "last_watered": "2026-05-10"},
    {"name": "leaf salad", "watering_frequency_days": 1, "last_watered": "2026-05-10"}
]
plants_to_water, advice = get_watering_advice_and_update_dates(plants, 25.0, 0.0)
print("Plants to water:", plants_to_water)
print("Advice:", advice)