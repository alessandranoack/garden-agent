# Tests the weather module: coordinate lookup by location name and today's weather retrieval.

import sys
sys.path.append(".")
from weather import get_coordinates, get_weather_today

print("Coordinates:", get_coordinates("Zofingen, Switzerland"))
print("Weather today:", get_weather_today("Zofingen, Switzerland"))