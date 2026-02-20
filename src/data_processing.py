from sklearn.preprocessing import StandardScaler


def compute_weather_impact(row):
    wind_penalty = row["wind_speed"] * 0.3
    direction_penalty = abs(180 - row["wind_direction"]) * 0.01
    temp_penalty = abs(25 - row["temperature"]) * 0.2
    return wind_penalty + direction_penalty + temp_penalty


def preprocess_data(df):

    # Weather feature
    df["weather_impact"] = df.apply(compute_weather_impact, axis=1)

    # Route cost target
    df["route_cost"] = (
        df["distance"] +
        df["terrain_elevation"] * 0.05 +
        df["weather_impact"] +
        df["obstacle_factor"] * 100
    )

    scaler = StandardScaler()

    feature_columns = [
        "latitude",
        "longitude",
        "temperature",
        "wind_speed",
        "wind_direction",
        "terrain_elevation",
        "obstacle_factor"
    ]

    df[feature_columns] = scaler.fit_transform(df[feature_columns])

    return df