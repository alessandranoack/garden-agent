# Main entry point for the garden agent. Runs daily to send watering advice via email.

import json
from weather import get_weather_today
from claude_client import get_watering_advice
from email_sender import send_watering_email

def load_garden_data():
    with open("plants.json", "r") as f:
        return json.load(f)

def main():
    garden = load_garden_data()
    postcode = garden["postcode"]
    plants = garden["plants"]

    today_temperature, today_precipitation = get_weather_today(postcode)
    advice = get_watering_advice(plants, today_temperature, today_precipitation)
    send_watering_email(advice)

main()