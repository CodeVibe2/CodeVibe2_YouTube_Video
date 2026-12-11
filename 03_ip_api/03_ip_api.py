"""
CodeVibe2 | IP Information API
Shows public, general information about an IP address.
Install: pip install requests
"""

import requests

ip = input("Enter an IP address: ").strip()

if not ip:
    print("Please enter an IP address.")
else:
    url = f"https://ipwho.is/{ip}"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()

        if data.get("success"):
            connection = data.get("connection") or {}

            print("\n--- IP INFORMATION ---")
            print("IP:", data.get("ip", "Unknown"))
            print("Country:", data.get("country", "Unknown"))
            print("Region:", data.get("region", "Unknown"))
            print("City:", data.get("city", "Unknown"))
            print("ISP:", connection.get("isp", "Unknown"))
        else:
            print("The API could not find information for this IP.")
            print("Reason:", data.get("message", "Unknown error"))

    except requests.exceptions.RequestException as error:
        print("Network error:", error)
    except ValueError:
        print("The API returned invalid JSON.")
