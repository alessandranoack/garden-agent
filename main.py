# Main entry point for the garden agent. Runs daily to send watering advice via email.

import json
from weather import get_weather_today
from claude_client import get_watering_advice_and_update_dates
from email_sender import send_watering_email
from datetime import date
from weather import get_precipitation_history

def load_garden_data():
    with open("plants.json", "r") as f:
        return json.load(f)
    
def update_last_watered(garden, plants_to_water):
    print("Previous Data:\n", json.dumps(garden, indent=4),"\n-----")
    today = date.today().isoformat()
    for plant in garden["plants"]:
        if plant["name"] in plants_to_water:
            plant["last_watered"] = today
            print("Updated: ", plant["name"])
    with open("plants.json", "w") as f:
        json.dump(garden, f, indent=4)
    print("JSON updated.\n-----\nNew data:", json.dumps(garden, indent=4),"\n-----")

def main():
    garden = load_garden_data()
    postcode = garden["postcode"]
    plants = garden["plants"]
    precipitation_history = get_precipitation_history(postcode)
        
    today_temperature, today_precipitation = get_weather_today(postcode)
    plants_to_water, advice = get_watering_advice_and_update_dates(plants, today_temperature, today_precipitation,precipitation_history)
    send_watering_email(advice)
    update_last_watered(garden, plants_to_water)

main()