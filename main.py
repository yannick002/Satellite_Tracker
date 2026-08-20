# main.py
from src.earth import create_earth
from src.stars import create_starfield
from src.launches import fetch_launches, build_launch_points_and_labels
from src.scene import build_scene

def main():
    sphere, tex = create_earth()
    star_cloud = create_starfield()
    launches = fetch_launches(limit=5)
    points, labels = build_launch_points_and_labels(launches)

    plotter = build_scene(sphere, tex, star_cloud, points, labels)
    plotter.show(auto_close=False)

if __name__ == "__main__":
    main()