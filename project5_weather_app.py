import requests

API_key = "b925ec303458502fe4b7e3224ef07170"

# Get latitude & longitude using Geocoding API
def get_coordinates(place_name):

    geo_url = f"http://api.openweathermap.org/geo/1.0/direct?q={place_name},IN&limit=1&appid={API_key}"

    response = requests.get(geo_url)
    data = response.json()

    if len(data) == 0:
        print(" Location not found!")
        return None,None

    lat = data[0]["lat"]
    lon = data[0]["lon"]
    return lat, lon

def get_weather(lat,lon,place_name):

    weather_url = f"https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={API_key}&units=metric"

    response = requests.get(weather_url)
    data = response.json()

    if data["cod"] != 200:
        print("Weather data not found!")
        return
    
    temperature = data["main"]["temp"]
    humidity = data["main"]["humidity"]
    weather_desc = data["weather"][0]["description"]
    wind_speed = data["wind"]["speed"]

    print("\n Weather Details")
    print("--------------------")
    print(f"Location    : {place_name}")
    print(f"Temperature : {temperature} °C")
    print(f"Humidity    : {humidity} %")
    print(f"Condition   : {weather_desc}")
    print(f"Wind Speed  : {wind_speed} m/s")

while True:
    place_name = input("Enter Village/City Name or Type 'exit' to quit :")

    if place_name.lower() == "exit":
        print("Goodbye..")
        break

    lat, lon = get_coordinates(place_name)

    if lat and lon:
        get_weather(lat, lon, place_name)