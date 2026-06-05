import requests 

def get_weather(city):
    city = input("Enter the city name: ")
    api_key = "612892cd6d89035fc37b8a6f4734ced2"
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    response = requests.get(url)
    data = response.json()
  
    if data["cod"] == 200:
        temperature = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        description = data["weather"][0]["description"]
        print(f"The temperature in {city} is {temperature}°C , the humidity is {humidity}% with {description}.")
    else:
        print(f"City {city} not found.")
get_weather('city')