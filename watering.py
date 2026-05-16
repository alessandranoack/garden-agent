# This module contains functions related to watering plants, such as calculating how many days since a plant was last watered and determining if a plant needs watering based on its watering frequency and today's precipitation.
from datetime import date 

def days_since_watered(last_watered_str):
    last_watered = date.fromisoformat(last_watered_str)
    today = date.today()
    delta = today - last_watered
    return delta.days

def needs_watering(plant, today_precipitation):
    days_overdue = days_since_watered(plant["last_watered"]) >= plant["watering_frequency_days"]
    rained_enough = today_precipitation > 5

    if rained_enough:
        return False
    
    if days_overdue:
        return True
    
    return False