import asyncio
import requests
import pycountry
import folium
import tkinter as tk
from tkinter import filedialog
from pathlib import Path
from winsdk.windows.devices.geolocation import Geolocator

# Default save location: same folder as this script
DEFAULT_OUTPUT = Path(__file__).resolve().parent / "map.html"


def choose_save_location(default_path: Path) -> Path:
    """Ask the user whether to use the default location or pick one."""
    answer = input(
        "Save map.html to the (d)efault location or (c)hoose a location? [d/c]: "
    ).strip().lower()

    if answer == "c":
        root = tk.Tk()
        root.withdraw()
        root.attributes("-topmost", True)

        chosen = filedialog.asksaveasfilename(
            title="Save map as",
            initialdir=str(default_path.parent),
            initialfile=default_path.name,
            defaultextension=".html",
            filetypes=[("HTML files", "*.html"), ("All files", "*.*")],
        )
        root.destroy()

        if chosen:
            return Path(chosen)
        print("No location chosen. Using the default location.")

    return default_path


async def get_location():
    # --- IP-based info (city, region, country, ISP) ---
    response = requests.get("https://ipinfo.io/json").json()

    city = response['city']
    region = response['region']
    ip = response['ip']
    isp = response['org']
    ip_lat, ip_lng = map(float, response['loc'].split(','))

    country_code = response['country']
    country = pycountry.countries.get(alpha_2=country_code)
    country_name = country.name if country else country_code

    print(f"IP: {ip}")
    print(f"City: {city}")
    print(f"Region: {region}")
    print(f"Country: {country_name}")
    print(f"ISP: {isp}")

    # --- GPS/Wi-Fi based coordinates (Windows Location Services) ---
    geolocator = Geolocator()
    pos = await geolocator.get_geoposition_async()
    latitude = pos.coordinate.point.position.latitude
    longitude = pos.coordinate.point.position.longitude

    print(f"Latitude, Longitude: {latitude}, {longitude}")

    # --- Map with both locations ---
    mymap = folium.Map(location=[latitude, longitude], zoom_start=13)

    # Precise GPS/Wi-Fi location
    folium.Circle(
        [latitude, longitude],
        radius=50,
        color="blue",
        fill=True,
        popup="Windows Location (GPS/Wi-Fi)"
    ).add_to(mymap)

    # IP-based location (for comparison)
    folium.Circle(
        [ip_lat, ip_lng],
        radius=50,
        color="red",
        fill=True,
        popup=f"IP Location ({city})"
    ).add_to(mymap)

    # Ask where to save
    output_file = choose_save_location(DEFAULT_OUTPUT)
    mymap.save(output_file)
    print(f"Map saved to {output_file}")


asyncio.run(get_location())