# ==========================================
# Project : Weather Application
# Author  : Golla Ramesh Karthik Dheeraj
# Internship : Codveda Technologies
# ==========================================

import requests

print("=" * 40)
print("        WEATHER APPLICATION")
print("=" * 40)

while True:

    city = input("\nEnter city name (or type 'exit' to quit): ")

    if city.lower() == "exit":
        print("\nThank you for using the Weather Application!")
        break

    geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1"

    geo_response = requests.get(geo_url).json()

    if "results" not in geo_response:
        print("\nCity not found! Please try again.")
        continue

    latitude = geo_response["results"][0]["latitude"]
    longitude = geo_response["results"][0]["longitude"]
    country = geo_response["results"][0]["country"]

    weather_url = (
        f"https://api.open-meteo.com/v1/forecast?"
        f"latitude={latitude}&longitude={longitude}"
        f"&current=temperature_2m,relative_humidity_2m,wind_speed_10m"
    )

    weather = requests.get(weather_url).json()

    print("\n" + "=" * 40)
    print("         WEATHER REPORT")
    print("=" * 40)
    print(f"City        : {city.title()}")
    print(f"Country     : {country}")
    print(f"Temperature : {weather['current']['temperature_2m']} °C")
    print(f"Humidity    : {weather['current']['relative_humidity_2m']} %")
    print(f"Wind Speed  : {weather['current']['wind_speed_10m']} km/h")
    print("=" * 40)