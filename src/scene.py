# src/scene.py
import math
import pyvista as pv
from src.constants import *

def build_scene(sphere, tex, star_cloud, points, labels, satellite_point, satellite_path):
    plotter = pv.Plotter()
    #Earth sphere
    plotter.add_mesh(sphere, texture=tex)

    #Stars
    plotter.add_mesh(
        star_cloud, scalars="brightness", cmap="bone",
        point_size=2.0, render_points_as_spheres=True,
        lighting=False, show_scalar_bar=False, reset_camera=False,
    )

    #Launches
    launch_cloud = pv.PolyData(points)
    plotter.add_mesh(launch_cloud, point_size=12)
    plotter.add_point_labels(
        points, labels, font_size=14, text_color="white",
        shape="rounded_rect", shape_color="black", shape_opacity=0.35,
        margin=3, always_visible=False, point_size=0,
    )
    #Satellite
    plotter.add_mesh(satellite_point, color="green", lighting = True)

    #Satellite path
    orbit_path = pv.Spline(satellite_path, n_points=500)
    plotter.add_mesh(
        orbit_path, color="yellow", line_width=3
    )

    #Background and camera settings
    plotter.background_color = "black"
    plotter.enable_terrain_style()

    cx, cy, cz = sphere.center #technically, this is (0, 0, 0) for the Earth sphere, but let's keep it general

    min_camera_distance = EARTH_RADIUS_KM * 1.25
    start_camera_distance = EARTH_RADIUS_KM * 3

    plotter.camera.SetPosition(start_camera_distance, start_camera_distance, start_camera_distance)
    plotter.reset_camera_clipping_range()

    def clamp_camera_distance(*_):
        px, py, pz = plotter.camera.position
        dx, dy, dz = px - cx, py - cy, pz - cz
        distance = math.sqrt(dx * dx + dy * dy + dz * dz)
        if distance >= min_camera_distance:
            return

        if distance == 0.0:
            dx, dy, dz = 0.0, 0.0, 1.0
            distance = 1.0

        scale = min_camera_distance / distance
        plotter.camera.SetPosition(cx + dx * scale, cy + dy * scale, cz + dz * scale)

    plotter.iren.add_observer("MouseWheelForwardEvent", clamp_camera_distance)
    plotter.iren.add_observer("InteractionEvent", clamp_camera_distance)
    return plotter