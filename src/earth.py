import pyvista as pv
import numpy as np
from src.constants import *

def create_earth(texture_path = "assets/worldimg.jpg", radius = EARTH_RADIUS_KM):
    sphere = pv.Sphere(radius = radius, start_theta=270.001, end_theta=270, theta_resolution=100, phi_resolution=100)
    sphere.active_texture_coordinates = np.zeros((sphere.points.shape[0], 2))
    for i in range(sphere.points.shape[0]):
        x, y, z = sphere.points[i]
        sphere.active_texture_coordinates[i] = [
            0.5 + np.arctan2(-x, y) / (2 * np.pi),
            0.5 + np.arcsin(z / np.linalg.norm([x, y, z])) / np.pi,
        ]
    tex = pv.read_texture(texture_path)
    return sphere, tex