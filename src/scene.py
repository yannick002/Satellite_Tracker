# src/scene.py
import pyvista as pv
import numpy as np
from src.constants import *

def build_scene(sphere, tex, star_cloud, points, labels):
    plotter = pv.Plotter()
    plotter.add_mesh(sphere, texture=tex)

    plotter.add_mesh(
        star_cloud, scalars="brightness", cmap="bone",
        point_size=2.0, render_points_as_spheres=True,
        lighting=False, show_scalar_bar=False, reset_camera=False,
    )

    launch_cloud = pv.PolyData(points)
    plotter.add_mesh(launch_cloud, color="red", point_size=12, render_points_as_spheres=True)
    plotter.add_point_labels(
        points, labels, font_size=14, text_color="white",
        shape="rounded_rect", shape_color="black", shape_opacity=0.35,
        margin=3, always_visible=False, point_size=0,
    )
    plotter.background_color = "black"
    plotter.enable_terrain_style()
    return plotter