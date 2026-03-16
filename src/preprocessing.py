import pandas as pd

def load_data():

    df = pd.read_csv("data/traffic_accidents_dataset.csv")

    df = df.dropna()

    return df