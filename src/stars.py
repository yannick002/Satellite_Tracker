import pyvista as pv
import numpy as np

from src.constants import EARTH_RADIUS_KM


def create_starfield (num_stars = 1000, star_distance = EARTH_RADIUS_KM*30):
    phi = np.random.uniform(0, 2 * np.pi, num_stars)
    costheta = np.random.uniform(-1, 1, num_stars)
    theta = np.arccos(costheta)

    x_stars = star_distance * np.sin(theta) * np.cos(phi)
    y_stars = star_distance * np.sin(theta) * np.sin(phi)
    z_stars = star_distance * np.cos(theta)

    star_points = np.column_stack((x_stars, y_stars, z_stars))
    star_cloud = pv.PolyData(star_points)
    star_cloud["brightness"] = np.random.uniform(0.5, 1.0, num_stars)
    return star_cloud