import requests
import json

def get_christmas_countdown():
    """
    Fetches the countdown data to Christmas from an API.
    URL: https://christmascountdown.live/api
    """
    url = "https://christmascountdown.live/api"

    response = requests.get(url)  # GET-förfrågan till API
    if response.status_code == 200:
        data = response.json()
        print(data)  # För att visa vad som kommer tillbaka
        # TODO: Hämta 'days', 'hours', 'minutes', 'seconds' från data
    else:
        print("Kunde inte hämta data från API:et.")
        return None

def display_countdown():
    """
    Displays the countdown in a formatted way.
    """
    countdown = get_christmas_countdown()
    if countdown:
        # TODO: Använd data för att skriva ut en nedräkning
        print("🎄 Tid till jul: ...")
    else:
        print("Misslyckades med att hämta nedräkningen.")

if __name__ == "__main__":
    display_countdown()
