import requests

ACCESS_KEY = "DIN_API_NYCKEL"  # TODO: Lägg in din Unsplash API-nyckel här

def get_christmas_images():
    """
    Fetch random Christmas-themed images using the Unsplash API.
    """
    url = "https://api.unsplash.com/search/photos"
    query_params = {
        "query": "christmas",
        "per_page": 3,
        "client_id": ACCESS_KEY
    }

    response = requests.get(url, params=query_params)  # GET-förfrågan med query-parametrar
    if response.status_code == 200:
        data = response.json()
        print(data)  # Visa JSON-resultatet
        # TODO: Extrahera bild-URL:er från 'results'
    else:
        print("Misslyckades med att hämta bilder.")
        return []

def display_images():
    """
    Displays the fetched image URLs.
    """
    print("Hämtar julbilder... 🎄")
    image_urls = get_christmas_images()
    if image_urls:
        # TODO: Loopa igenom URL:er och skriv ut dem
        print("Bild 1: ...")
    else:
        print("Inga bilder hittades.")

if __name__ == "__main__":
    display_images()
