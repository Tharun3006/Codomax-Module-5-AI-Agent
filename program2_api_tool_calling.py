# Program 2: API Tool Calling

import requests

def get_weather(city):
    url = f"https://wttr.in/{city}?format=3"

    try:
        response = requests.get(url, timeout=15)

        if response.status_code == 200:
            return response.text
        else:
            return "Unable to retrieve weather."

    except requests.RequestException:
        return "API connection failed."

# Calling the weather tool
city = "Chennai"
result = get_weather(city)

print("AI Agent Weather Tool")
print(result)
