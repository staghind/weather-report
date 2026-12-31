import json
from urllib.request import urlopen
#used to convert spaces to plus in input (ex. new york to new+york)
from urllib.parse import quote_plus

#asks for city
while True:
    name= input("Nearest City: ")

    #creates variable with url for checking lat and lon from city
    geocod_url= f"https://geocoding-api.open-meteo.com/v1/search?name={quote_plus(name)}"

    #gets results
    with urlopen(geocod_url) as response:
        location= json.load(response)
    #doesnt ask for city again if its found
    if location.get("results"):
        break
    #only prints if there werent results
    print("City not found.")




#gets lat and lon
lat= location["results"][0]["latitude"]
lon= location["results"][0]["longitude"]


#sets the url to a string setting the lat and lon
openmeteo_url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current=temperature_2m,wind_speed_10m&temperature_unit=fahrenheit&wind_speed_unit=mph"

with urlopen(openmeteo_url) as response:
    weather_info= json.load(response)
#gets the weather information from open meteo and puts it in a dictionary
print("weather report:")
print("temperature:", weather_info["current"]["temperature_2m"])
print("wind speed:", weather_info["current"]["wind_speed_10m"])


input()
