import matplotlib.pyplot as plt
from netflix_data_project.config import FIGURES_PATH


def plot_movies_vs_tv(counts):

    counts.plot(kind="bar")

    plt.title("Movies vs TV Shows")

    plt.xlabel("Type")

    plt.ylabel("Count")

    plt.savefig(FIGURES_PATH + "movies_vs_tv.png")

    plt.show()

def plot_release_years(yearly_counts):

    yearly_counts.plot()

    plt.title("Release Year Trends")

    plt.xlabel("Year")

    plt.ylabel("Number of Shows")

    plt.savefig(FIGURES_PATH + "release_year_trend.png")

    plt.show()


def plot_country_analysis(country_counts):

    country_counts.plot(kind="bar")

    plt.title("Top 10 Countries")

    plt.xlabel("Country")

    plt.ylabel("Number of Shows")

    plt.savefig(FIGURES_PATH + "country_analysis.png")

    plt.show()

def plot_genre_analysis(genre_counts):

    genre_counts.plot(kind="bar")

    plt.title("Top 10 Genres")

    plt.xlabel("Genre")

    plt.ylabel("Number of Shows")

    plt.savefig(FIGURES_PATH + "genre_analysis.png")

    plt.show()