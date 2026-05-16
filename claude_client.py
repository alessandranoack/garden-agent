# This module handles communication with the Claude API.

from dotenv import load_dotenv
import anthropic
import os

load_dotenv()

def get_watering_advice(plants, today_temperature, today_precipitation):
    client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

    plant_info = ""
    for plant in plants:
        plant_info += f"- {plant['name']}: last watered {plant['last_watered']}, needs water every {plant['watering_frequency_days']} days\n"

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
