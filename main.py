# main.py
import sys
import weather

def main():
    if len(sys.argv) < 2:
        print("Usage: python main.py <city_name>")
        return

    city = " ".join(sys.argv[1:])
    print(f"Fetching weather for {city}...")

    data = weather.fetch_weather(city)
    if data:
        print(f"\nCity: {data['city']}")
        print(f"Temperature: {data['temperature']}°C")
        print(f"Humidity: {data['humidity']}%")
        print(f"Condition: {data['condition'].capitalize()}")
        
        save = input("\nDo you want to save this data? (y/n): ").strip().lower()
        if save == "y":
            weather.save_weather_to_file(data)
    else:
        print("No data found for the specified city.")

if __name__ == "__main__":
    main()
