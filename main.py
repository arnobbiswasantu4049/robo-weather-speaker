import requests
import pyttsx3
import json

engine = pyttsx3.init()
engine.setProperty('rate', 150)  # speed
engine.setProperty('volume', 1.0)  # volume 0.0 to 1.0

city = input("Enter the name of the city: ")

url = f"https://api.weatherapi.com/v1/current.json?key=fde5919d7b5b44ab896203701261302&q={city}"

r = requests.get(url)

if r.status_code == 200:
    wdic = json.loads(r.text)

    country = wdic['location']['country']
    city_name = wdic['location']['name']
    temp_c = wdic['current']['temp_c']
    condition = wdic['current']['condition']['text']

    print(f"Country: {country}")
    print(f"City: {city_name}")
    print(f"Temperature (°C): {temp_c}")
    print(f"Condition: {condition}")

    speech = f"The weather in {city_name}, {country} is {condition} with a temperature of {temp_c} degrees Celsius."
    engine.say(speech)
    engine.runAndWait()

else:
    print("Error fetching data, please check city name or API key")
    engine.say("Sorry, I could not fetch the weather information.")
    engine.runAndWait()
