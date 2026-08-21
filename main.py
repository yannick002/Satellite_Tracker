# main.py
from src.earth import create_earth
from src.stars import create_starfield
from src.launches import fetch_launches, build_launch_points_and_labels
from src.scene import build_scene
from src.satellites import fetch_satellite, add_satellite_to_scene, calculate_path


def main():
    sphere, tex = create_earth()
    star_cloud = create_starfield()
    launches = fetch_launches(limit=5)
    points, labels = build_launch_points_and_labels(launches)
    satellite = fetch_satellite(norad_id=60528)
    satellite_point = add_satellite_to_scene(satellite["tle1"], satellite["tle2"], satellite["info"]["satname"])
    satellite_path = calculate_path(satellite["tle1"], satellite["tle2"], satellite["info"]["satname"])
    print(satellite_path)

    plotter = build_scene(sphere, tex, star_cloud, points, labels, satellite_point, satellite_path)
    plotter.show(auto_close=False)

if __name__ == "__main__":
    main()