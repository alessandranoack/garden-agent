# This module fetches weather data and coordinates from Open-Meteo for a given location.

import requests

PAST_DAYS = 30
TODAY_INDEX = PAST_DAYS

def get_coordinates_by_location_name(location_name):
    url = "https://geocoding-api.open-meteo.com/v1/search"
    params = {
        "name": location_name,
        "count": 1,
        "language": "en",
        "format": "json"
    }

    response = requests.get(url, params=params)
    data = response.json()

    if "results" not in data or len(data["results"]) == 0:
        raise ValueError(f"Location '{location_name}' not found. Please be more specific.")

    result = data["results"][0]
    return result["latitude"], result["longitude"]

def get_coordinates_by_postcode(postcode):
    url = "https://geocoding-api.open-meteo.com/v1/search"
    params = {
        "name": postcode,
        "postcodes": [postcode],
        "count": 1,
        "language": "en",
        "format": "json"
    }

    response = requests.get(url, params=params)
    data = response.json()

    if "results" not in data or len(data["results"]) == 0:
        raise ValueError(f"Location '{postcode}' not found. Please be more specific.")

    result = data["results"][0]
    return result["latitude"], result["longitude"]

def get_weather(latitude, longitude):
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "daily": "precipitation_sum,temperature_2m_max",
        "past_days": PAST_DAYS,
        "forecast_days": 3,
        "timezone": "Europe/Zurich"
    }

    response = requests.get(url, params=params)
    data = response.json()

    return data

def get_weather_today(postcode):
    latitude, longitude = get_coordinates_by_postcode(postcode)
    weather = get_weather(latitude, longitude)
    today_temperature = weather["daily"]["temperature_2m_max"][TODAY_INDEX]
    today_precipitation = weather["daily"]["precipitation_sum"][TODAY_INDEX]
    return today_temperature, today_precipitation

def get_precipitation_history(postcode):
    latitude, longitude = get_coordinates_by_postcode(postcode)
    weather = get_weather(latitude, longitude)
    
    dates = weather["daily"]["time"][:TODAY_INDEX]
    precipitation = weather["daily"]["precipitation_sum"][:TODAY_INDEX]
    
    return list(zip(dates, precipitation))