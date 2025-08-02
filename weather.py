#To access built-in Python modules
#To access third-party libraries
import sys
import requests

#This is to create console and border around the output
from rich.console import Console
from rich.panel import Panel 
from rich.text import Text

#API endpopints for weather data
GEOCODING_API_URL="https://geocoding-api.open-meteo.com/v1/search"
WEATHER_API_URL="https://api.open-meteo.com/v1/forecast"

#This gets the co-ordinates of the location in the form of latitude and longitude
def get_coordinates(city_name):
    params={"name": city_name, "count":1}
    try:
        response=requests.get(GEOCODING_API_URL, params=params)
        response.raise_for_status()
        data=response.json()
        if "results" in data and len(data["results"]) >0:
            location=data["results"][0]
            return location["latitude"], location["longitude"], location.get("country", "")
        else:
            print(f"Error: Could not find coordinates for city '{city_name}'.")
            return None, None, None
    except requests.exceptions.RequestException as e:
        print(f"Error connecting to the Geocoding API: {e}")
        return None, None, None

        