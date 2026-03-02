import pandas as pd
from netflix_data_project.config import DATA_PATH


def load_data():
    
    df = pd.read_csv(DATA_PATH)

    return df