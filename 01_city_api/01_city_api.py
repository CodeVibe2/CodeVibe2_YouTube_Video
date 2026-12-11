import requests

city = input("Enter city name: ").strip()

url = "https://geocoding-api.open-meteo.com/v1/search"

params = {
    "name": city,
    "count": 5,
    "language": "en",
    "format": "json"
}

try:
    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()

    data = response.json()

    if data.get("results"):
        print("\n--- CITY INFORMATION ---")

        for place in data["results"]:
            print("\nCity:", place.get("name"))
            print("Country:", place.get("country"))
            print("Latitude:", place.get("latitude"))
            print("Longitude:", place.get("longitude"))
            print("Timezone:", place.get("timezone"))

    else:
        print("City not found!")

except requests.exceptions.RequestException:
    print("Connection error!")

except ValueError:
    print("Invalid API response!")