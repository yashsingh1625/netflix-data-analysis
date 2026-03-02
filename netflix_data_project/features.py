def clean_data(df):

    # Remove rows where type is missing
    df = df.dropna(subset=["type"])

    # Fill missing country values
    df["country"] = df["country"].fillna("Unknown")

    # Fill missing director values
    df["director"] = df["director"].fillna("Unknown")

    # Fill missing cast values
    df["cast"] = df["cast"].fillna("Unknown")

    return df

import pandas as pd
from netflix_data_project.config import PROCESSED_DATA_PATH


def save_clean_data(df):

    df.to_csv(PROCESSED_DATA_PATH, index=False)

    print("\nCleaned dataset saved successfully")


def movies_vs_tv_analysis(df):

    counts = df["type"].value_counts()

    print("\nMovies vs TV Shows:\n")
    print(counts)

    return counts

def release_year_analysis(df):

    yearly_counts = df["release_year"].value_counts().sort_index()

    print("\nRelease Year Analysis:\n")

    print(yearly_counts)

    return yearly_counts

def country_analysis(df):

    country_counts = df["country"].value_counts().head(10)

    print("\nTop 10 Countries:\n")

    print(country_counts)

    return country_counts

def genre_analysis(df):

    genre_counts = df["listed_in"].value_counts().head(10)

    print("\nTop 10 Genres:\n")

    print(genre_counts)

    return genre_counts