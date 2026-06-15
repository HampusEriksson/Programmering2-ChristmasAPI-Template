import requests
import time

def fetch_santa_location():
    """
    Fetch Santa's location data from a fictional Santa tracker API.
    URL: https://api.santatracker.live
    """
    url = "https://api.santatracker.live"

    response = requests.get(url)  # GET-förfrågan till API
    if response.status_code == 200:
        data = response.json()
        print(data)  # Visa JSON-data
        # TODO: Hämta Santa's 'latitude' och 'longitude' från datan
    else:
        print("Kunde inte hämta data om Santa.")
        return None

def track_santa():
    """
    Continuously fetches and displays Santa's location.
    """
    print("🎅 Spårar Santa Claus...")
    for _ in range(5):  # Kör 5 uppdateringar
        location = fetch_santa_location()
        if location:
            # TODO: Visa Santa's plats i rätt format
            print("Santa är här: ...")
        else:
            print("Ingen plats hittades.")
        time.sleep(2)

if __name__ == "__main__":
    track_santa()
