# ==========================================================
# Weather Module
# Author : Piyush Ranjan
# Description:
# Fetches real-time weather information using
# the OpenWeatherMap API.
# ==========================================================

import requests
from config import WEATHER_API_KEY


# ----------------------------------------------------------
# Function : Get Weather
# ----------------------------------------------------------
def get_weather(city):
    """
    Fetches weather details for the given city.
    """

    if not WEATHER_API_KEY:
        return "Weather API key is missing. Please check config.py."

    base_url = "https://api.openweathermap.org/data/2.5/weather"

    parameters = {
        "q": city,
        "appid": WEATHER_API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(base_url, params=parameters, timeout=10)
        data = response.json()

        if response.status_code != 200:
            message = data.get("message", "Unknown error")
            return f"Sorry, I couldn't fetch the weather.\nReason: {message}"

        city_name = data["name"]
        country = data["sys"]["country"]

        temperature = data["main"]["temp"]
        feels_like = data["main"]["feels_like"]
        humidity = data["main"]["humidity"]

        description = data["weather"][0]["description"].title()

        wind_speed = data["wind"]["speed"]

        weather_report = (
            f"\n📍 City        : {city_name}, {country}\n"
            f"🌤 Condition   : {description}\n"
            f"🌡 Temperature : {temperature}°C\n"
            f"🥵 Feels Like  : {feels_like}°C\n"
            f"💧 Humidity    : {humidity}%\n"
            f"🌬 Wind Speed  : {wind_speed} m/s"
        )

        return weather_report

    except requests.exceptions.ConnectionError:
        return "Unable to connect to the weather service. Please check your internet connection."

    except requests.exceptions.Timeout:
        return "The weather service is taking too long to respond."

    except Exception as e:
        return f"An unexpected error occurred: {e}"


# ----------------------------------------------------------
# Testing Weather Module
# ----------------------------------------------------------
if __name__ == "__main__":

    print("=" * 40)
    print("     Shivans Weather Assistant")
    print("=" * 40)

    city = input("Enter City Name: ")

    report = get_weather(city)

    print("\n" + "=" * 40)
    print("Weather Report")
    print("=" * 40)
    print(report)