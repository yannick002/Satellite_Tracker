import requests
from config import N2YO_API_KEY

def fetch_satellite_tle(norad_id=60528):
    url = f"https://api.n2yo.com/rest/v1/satellite/tle/{norad_id}/&apiKey={N2YO_API_KEY}"
    response = requests.get(url, timeout=60)
    return response.json()