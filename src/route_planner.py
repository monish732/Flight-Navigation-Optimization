import math


def haversine(lat1, lon1, lat2, lon2):
    R = 6371
    lat1, lon1 = math.radians(lat1), math.radians(lon1)
    lat2, lon2 = math.radians(lat2), math.radians(lon2)

    dlat = lat2 - lat1
    dlon = lon2 - lon1

    a = math.sin(dlat/2)**2 + math.cos(lat1)*math.cos(lat2)*math.sin(dlon/2)**2
    return R * 2 * math.atan2(math.sqrt(a), math.sqrt(1-a))


def plan_routes(df, model):

    visited = []
    remaining = df.copy()

    current = remaining.iloc[0]
    visited.append((current["latitude"], current["longitude"]))
    remaining = remaining.drop(remaining.index[0])

    fuel_budget = 5000

    while not remaining.empty:

        best_score = float("inf")
        best_index = None
        best_row = None

        for idx, row in remaining.iterrows():

            features = [[
                row["latitude"],
                row["longitude"],
                row["temperature"],
                row["wind_speed"],
                row["wind_direction"],
                row["terrain_elevation"],
                row["obstacle_factor"]
            ]]

            predicted_cost = model.predict(features)[0]

            geo_distance = haversine(
                current["latitude"],
                current["longitude"],
                row["latitude"],
                row["longitude"]
            )

            total_score = predicted_cost + geo_distance

            if total_score < best_score and geo_distance < fuel_budget:
                best_score = total_score
                best_index = idx
                best_row = row

        if best_row is None:
            break

        fuel_budget -= haversine(
            current["latitude"],
            current["longitude"],
            best_row["latitude"],
            best_row["longitude"]
        )

        visited.append((best_row["latitude"], best_row["longitude"]))
        current = best_row
        remaining = remaining.drop(best_index)

    return [visited]