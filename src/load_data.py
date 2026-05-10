import pandas as pd

def load_dataset():

    df = pd.read_csv("data/expenses.csv")

    df = df.dropna()

    return df