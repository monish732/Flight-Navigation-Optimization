import pandas as pd
from src.data_processing import preprocess_data
from src.ml_model import train_model
from src.route_planner import plan_routes
from src.visualization import plot_routes


def main():

    df_raw = pd.read_csv("data/raw/flight_data_sample.csv")

    df_processed = preprocess_data(df_raw.copy())

    model = train_model(df_processed)

    routes = plan_routes(df_raw, model)

    plot_routes(routes, df_raw)


if __name__ == "__main__":
    main()