import matplotlib.pyplot as plt
import os


def plot_routes(routes, df):

    plt.figure(figsize=(10, 7))

    for route in routes:
        lats = [p[0] for p in route]
        lons = [p[1] for p in route]

        plt.plot(lons, lats, marker='o', linewidth=3)

    plt.scatter(df["longitude"], df["latitude"], s=150)

    plt.xlabel("Longitude")
    plt.ylabel("Latitude")
    plt.title("AI-Based Flight Route Optimization")
    plt.grid(True)

    os.makedirs("outputs/figures", exist_ok=True)
    plt.savefig("outputs/figures/optimized_routes.png")

    plt.show()