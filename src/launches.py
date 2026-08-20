import requests
import numpy as np

def fetch_launches(limit = 5):
    url_launch = f"https://lldev.thespacedevs.com/2.3.0/launches/?limit={limit}"
    response_launch = requests.get(url_launch, timeout=60)
    return response_launch.json()["results"]

def lat_lon_to_xyz(lat_deg, lon_deg, radius=6372.0):
    lat = np.radians(lat_deg)
    lon = np.radians(lon_deg)
    z = radius * np.sin(lat)
    r_xy = radius * np.cos(lat)
    x = -r_xy * np.sin(lon)
    y = r_xy * np.cos(lon)
    return x, y, z

def build_launch_points_and_labels(launches):
    points = []
    labels = []
    for launch in launches:
        pad = launch["pad"]
        lat, lon = pad.get("latitude"), pad.get("longitude")
        if lat is not None and lon is not None:
            points.append(lat_lon_to_xyz(float(lat), float(lon), radius=6372.0))
            name = launch["name"].split("|")[0].strip()
            labels.append(f"{name}\n{launch['net']}")
    return np.array(points), labels