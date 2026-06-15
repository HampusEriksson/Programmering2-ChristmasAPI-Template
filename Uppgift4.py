import requests

def fetch_random_christmas_fact():
    """
    Fetches a random Christmas fact or joke.
    URL: https://api.thechristmasapi.com/random
    """
    url = "https://api.thechristmasapi.com/random"

    response = requests.get(url)  # GET-förfrågan till API
    if response.status_code == 200:
        data = response.json()
        print(data)  # Visa JSON-data
        # TODO: Hämta 'fact' eller 'joke' från JSON-resultatet
    else:
        print("Kunde inte hämta en julfakta.")
        return None

def display_fact():
    """
    Displays the fetched Christmas fact or joke.
    """
    print("Hämtar en julfakta... 🎄")
    fact = fetch_random_christmas_fact()
    if fact:
        # TODO: Skriv ut faktan
        print("🎅 Julfakta: ...")
    else:
        print("Misslyckades med att hämta julfakta.")

if __name__ == "__main__":
    display_fact()
