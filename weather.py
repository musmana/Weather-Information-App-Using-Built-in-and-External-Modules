# weather.py
import requests
import json

API_KEY = "05edf5e47a7a6fd5d151a98de5de8c26"
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

def fetch_weather(city_name):
    try:
        params = {
            "q": city_name,
            "appid": API_KEY,
            "units": "metric"
        }
        response = requests.get(BASE_URL, params=params)
        data = response.json()

        if response.status_code == 200:
            weather_info = {
                "city": data["name"],
                "temperature": data["main"]["temp"],
                "humidity": data["main"]["humidity"],
                "condition": data["weather"][0]["description"]
            }
            return weather_info
        else:
            print("Error:", data.get("message", "Could not retrieve data"))
            return None
    except Exception as e:
        print("Error fetching weather:", e)
        return None

def save_weather_to_file(weather_info, filename="weather_data.json"):
    try:
        with open(filename, "a") as file:
            json.dump(weather_info, file, indent=4)
            file.write(",\n")
        print("Weather data saved to", filename)
    except Exception as e:
        print("Error saving data:", e)
