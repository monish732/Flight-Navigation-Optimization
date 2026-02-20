from sklearn.ensemble import RandomForestRegressor
import pickle
import os


def train_model(df):

    X = df[[
        "latitude",
        "longitude",
        "temperature",
        "wind_speed",
        "wind_direction",
        "terrain_elevation",
        "obstacle_factor"
    ]]

    y = df["route_cost"]

    model = RandomForestRegressor(n_estimators=150, random_state=42)
    model.fit(X, y)

    os.makedirs("outputs/models", exist_ok=True)

    with open("outputs/models/flight_model.pkl", "wb") as f:
        pickle.dump(model, f)

    print("Model trained successfully.")

    return model