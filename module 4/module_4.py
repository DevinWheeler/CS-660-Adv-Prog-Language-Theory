"""
Module 4: Recursion, Exception Handling, and Functional Constructs
Devin Wheeler 10/16/2026
"""

import json
from functools import reduce

DATA_FILE = "catalog.json"


def load_data(path):
    # Load the JSON data set. Handles missing files
    try:
        with open(path) as f:
            return json.load(f)

    except FileNotFoundError:
        print(f"Error: couldn't find {path}")

    return None


# ---------------- Part One: Recursion with Exception Handling ----------------


# 1.1: Recursive function that handles invalid inputs
def factorial(n):
    try:
        if isinstance(n, bool) or not isinstance(n, int):
            raise TypeError("n must be an integer")

        if n < 0:
            raise ValueError("n can't be negative")

        if n == 0:
            return 1

        return n * factorial(n - 1)

    except (TypeError, ValueError) as e:
        print(f"Invalid input: {e}")
        return None


# 1.2: Recursive function that processes nested data with exception handling
#      Counts every moon in the galaxies section
def count_moons(data):
    try:
        if isinstance(data, dict):
            count = len(data["moons"]) if "moons" in data else 0

            for value in data.values():
                count += count_moons(value)

            return count

        if isinstance(data, list):
            return sum(count_moons(item) for item in data)

        return 0

    except (TypeError, KeyError) as e:
        print(f"Couldn't process part of the data: {e}")

        return 0


# 1.3: Recursive function that navigates nested data and outputs the innermost leaf data
def innermost_leaves(data, depth=0):
    leaves = []
    try:
        if isinstance(data, dict):
            for value in data.values():
                leaves += innermost_leaves(value, depth + 1)

        elif isinstance(data, list):
            for item in data:
                leaves += innermost_leaves(item, depth + 1)

        else:
            leaves.append((depth, data))  # base case: a leaf value

    except RecursionError:
        print("Data is nested too deeply to process")

    return leaves


# ---------------- Part Two: Functional Constructs ----------------

# 2.1: Anonymous (lambda) function to manipulate the data set
#      Sort galaxies by distance, closest first
sort_by_distance = lambda items: sorted(items, key=lambda g: g["distance_ly"])

# Convert light-years to parsecs (1 parsec is about 3.26 ly)
ly_to_parsecs = lambda ly: round(ly / 3.26, 2)


# 2.2: Higher-order functions (I used map, filter, and reduce) to process the data set
def process_exoplanets(catalog):

    planets = [p for system in catalog["exoplanet_systems"] for p in system["planets"]]
    habitable = list(filter(lambda p: p["habitable_zone"], planets))
    names = list(
        map(lambda p: p["name"], habitable)
    ) 
    total_mass = reduce(lambda total, p: total + p["mass_earth_masses"], planets, 0)

    return names, round(total_mass, 2)


# 2.3: Higher-order function that accepts another function as an argument
def summary(p):
    return f"{p['name']} spins at {p['frequency_hz']} Hz"


def star_count(n):
    return f"{n['name']}: {len(n['forming_stars'])} forming stars"


def apply_to_objects(objects, func):
    results = []

    for obj in objects:
        try:
            results.append(func(obj))

        except (KeyError, TypeError) as e:
            print(f"Skipped {obj.get('name', 'unknown')}: {e}")

    return results


# ---------------- Run everything ----------------


def main():
    print("--- Part One ---\n")

    print("factorial(5):", factorial(5))
    factorial(-3)
    factorial("ten")
    factorial(True)

    data = load_data(DATA_FILE)
    if data is None:
        return
    catalog = data["astronomical_catalog"]

    print("\nTotal moons in galaxies:", count_moons(catalog["galaxies"]))
    count_moons(None)
    count_moons({"moons": 5})

    # 1.3 Print only the deepest leaf values.
    print("\nInnermost leaf data:")
    leaves = innermost_leaves(catalog) # I did not know if you wanted all leaves printed or just the deepest ones, so I printed the deepest ones. If you want all leaves, just print leaves instead of filtering by depth.
    if leaves:
        deepest_level = max(depth for depth, _ in leaves)
        for depth, value in leaves:
            if depth == deepest_level:
                print(value)
    else:
        print("No leaf data found.")

    print("\n--- Part Two ---\n")
    print("Galaxies by distance:")
    for g in sort_by_distance(catalog["galaxies"]):
        print(
            f"  {g['name']}: {g['distance_ly']:,} ly ({ly_to_parsecs(g['distance_ly']):,} pc)"
        )

    names, total_mass = process_exoplanets(catalog)
    print("\nHabitable zone planets:", names)
    print("Total exoplanet mass (Earth masses):", total_mass)

    print("\nPulsar summaries:")
    for line in apply_to_objects(catalog["pulsars"], summary):
        print(" ", line)

    print("\nNebula star counts:")
    for line in apply_to_objects(catalog["nebulae"], star_count):
        print(" ", line)


if __name__ == "__main__":
    main()
