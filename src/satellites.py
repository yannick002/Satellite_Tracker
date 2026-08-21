from datetime import datetime, timezone, timedelta
import requests
from skyfield.api import EarthSatellite, load, wgs84
from config import N2YO_API_KEY
from src.launches import lat_lon_to_xyz
from src.constants import EARTH_RADIUS_KM
import pyvista as pv
import numpy as np

def fetch_satellite(norad_id=60528):
    url = f"https://api.n2yo.com/rest/v1/satellite/tle/{norad_id}/&apiKey={N2YO_API_KEY}"
    response = requests.get(url, timeout=60)
    satellite = dict(response.json())
    satellite["tle1"] = satellite["tle"].split("\n")[0]
    satellite["tle2"] = satellite["tle"].split("\n")[1]
    return satellite

def calculate_satellite_position(tle1, tle2, satName, time = datetime.now(timezone.utc)):
    ts = load.timescale()
    satellite = EarthSatellite(tle1, tle2, satName, ts)
    t = ts.from_datetime(time)
    geocentric = satellite.at(t)
    subpoint = wgs84.subpoint(geocentric)
    return subpoint.latitude.degrees, subpoint.longitude.degrees, subpoint.elevation.km


def calculate_satellite_pass(tle1, tle2, satName, observer_lat, observer_lon, observer_elev=0.0):
    ts = load.timescale()
    t0 = ts.now()
    t1 = t0 + 1.0  # 1 day later

    satellite = EarthSatellite(tle1, tle2, satName, ts)
    observer = wgs84.latlon(observer_lat, observer_lon, observer_elev)
    times, events = satellite.find_events(observer, t0, t1, altitude_degrees=10.0)
    return times,events


def add_satellite_to_scene(tle1, tle2, satName):
    lat, lon, alt = calculate_satellite_position(tle1, tle2, satName)
    x, y, z = lat_lon_to_xyz(lat, lon, radius=EARTH_RADIUS_KM + alt)
    satellite = pv.Sphere(radius=50, center= (x,y,z))
    return satellite

def calculate_path(tle1, tle2, satName):
    # Implementation for calculating satellite path
    now = datetime.now(timezone.utc)
    positions = []
    for i in range(0,5400,10):
        time = now + timedelta(seconds=i)
        position = calculate_satellite_position(tle1, tle2, satName, time)
        x, y, z = lat_lon_to_xyz(position[0], position[1], radius=EARTH_RADIUS_KM + position[2])
        positions.append((x, y, z))
    positions_array = np.array(positions)
    return positions_array

