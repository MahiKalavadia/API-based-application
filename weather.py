import requests
import os

api_key = os.environ.get('WEATHER_API_KEY')
base_url = "https://api.openweathermap.org/data/2.5/weather"

city = input("Enter city name:")

params = {
    "q": city,
    "appid": api_key,
    "units": "metric"
}

response = requests.get(base_url, params=params)

if response.status_code == 200:
   data = response.json()
   city_name = data['name']
   Temperature = data['main']['temp']
   Humidity = data['main']['humidity']
   Weather = data['weather'][0]['description']
   Speed = data['wind']['speed']


   print(f"Temperature in {city_name}:-")
   print(f"Temperature is {Temperature}.")
   print(f"Humidity is {Humidity}.")
   print(f"Weather: {Weather}.")
   print(f"Speed of wind is {Speed}.")

else:
   print("City not found or API error ")