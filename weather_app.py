import requests

API_KEY = "4c87f9c15437becdd7c98d68d5124419"

city = input("Enter city name: ")

url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

response = requests.get(url)
data = response.json()

if data["cod"] == 200:

    temp = data["main"]["temp"]
    humidity = data["main"]["humidity"]
    weather = data["weather"][0]["main"].lower()
    description = data["weather"][0]["description"]
    wind_speed = data["wind"]["speed"]

    print("\nWeather Details")
    print("------------------------")
    print("City:", data["name"])
    print("Temperature:", temp, "°C")
    print("Humidity:", humidity, "%")
    print("Weather:", description)
    print("Wind Speed:", wind_speed, "m/s")

    print("\nTravel Advice")
    print("------------------------")

    if "rain" in weather:
        print("Carry an umbrella or raincoat.")
        print("Roads may be slippery. Drive carefully.")

    elif "thunderstorm" in weather:
        print("Avoid unnecessary travel.")
        print("Stay indoors if possible.")

    elif temp > 35:
        print("Very hot weather.")
        print("Carry water and avoid long outdoor trips.")

    elif temp < 10:
        print("Cold weather.")
        print("Wear warm clothes while travelling.")

    elif wind_speed > 10:
        print("Strong winds detected.")
        print("Be careful while riding a bike.")

    elif humidity > 80:
        print("High humidity.")
        print("Carry water and wear light clothes.")

    elif "clear" in weather:
        print("Great weather for travelling.")
        print("Perfect for sightseeing and outdoor activities.")

    else:
        print("Weather is normal.")
        print("Safe for travel.")

else:
    print("City not found!")