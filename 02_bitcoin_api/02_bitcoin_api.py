"""
CodeVibe2 | Bitcoin Price API
Uses CoinGecko's Demo API.
A free Demo API key is required.
Install: pip install requests
"""

import requests

api_key = input("Paste your CoinGecko Demo API key: ").strip()

if not api_key:
    print("An API key is required.")
else:
    url = "https://api.coingecko.com/api/v3/simple/price"

    params = {
        "ids": "bitcoin",
        "vs_currencies": "usd,eur",
        "include_24hr_change": "true"
    }

    headers = {
        "x-cg-demo-api-key": api_key
    }

    try:
        response = requests.get(
            url,
            params=params,
            headers=headers,
            timeout=10
        )
        response.raise_for_status()
        data = response.json()
        bitcoin = data["bitcoin"]

        print("\n--- BITCOIN PRICE ---")
        print("USD:", bitcoin["usd"])
        print("EUR:", bitcoin["eur"])

        if "usd_24h_change" in bitcoin:
            print("24h change:", round(bitcoin["usd_24h_change"], 2), "%")

        print("\nData provided by CoinGecko.")

    except requests.exceptions.HTTPError as error:
        print("The API rejected the request. Check your API key and usage limits.")
        print("Details:", error)
    except requests.exceptions.RequestException as error:
        print("Network error:", error)
    except (ValueError, KeyError):
        print("The API returned data in an unexpected format.")
