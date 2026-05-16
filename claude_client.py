# This module handles communication with the Claude API.

from dotenv import load_dotenv
import anthropic
import os
import json

load_dotenv()

client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

def build_plant_info(plants):
   
    plant_info = ""
    for plant in plants:
        plant_info += f"- {plant['name']}: last watered {plant['last_watered']}, needs water every {plant['watering_frequency_days']} days\n"
    return plant_info

def get_watering_advice(plants, today_temperature, today_precipitation):
  
    plant_info = build_plant_info(plants)

    message = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=1024,
        system="You are a helpful garden assistant.",
        messages=[
            {
                "role": "user",
                "content": f"""Today's weather in Zofingen, Switzerland:
- Temperature: {today_temperature}°C
- Precipitation: {today_precipitation}mm

My plants:
{plant_info}

Should I water my plants today? Give me a short, friendly recommendation for each plant."""
            }
        ]
    )

    return message.content[0].text

def get_watering_advice_and_update_dates(plants, today_temperature, today_precipitation, precipitation_history):

    plant_info = build_plant_info(plants)

    history_info = ""
    for date,precipitation in precipitation_history:
            history_info += f"- {date}: {precipitation}mm\n"

    message = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=1024,
        system="""You are a helpful garden assistant.
        You must always respond with valid JSON in exactly this format:
        {
        "plants_to_water": ["plant name"],
        "advice": "Your friendly watering advice here. Use markdown formatting with headers, bold text, and emojis. Make it fun to read."
        }
        Do not include anything outside the JSON. No intro text, no markdown, just the JSON object.""",
        messages=[
            {
                "role": "user",
                "content": f"""Today's weather in Zofingen, Switzerland:
        - Temperature: {today_temperature}°C
        - Precipitation: {today_precipitation}mm

        My plants:
        {plant_info}

        Precipitation history (last 30 days):
        {history_info}

        Should I water my plants today?"""
            }
        ]
    )

    raw = message.content[0].text
    raw = raw.strip()
    raw = raw.removeprefix("```json").removesuffix("```").strip()

    response = json.loads(raw)
    return response["plants_to_water"], response["advice"]