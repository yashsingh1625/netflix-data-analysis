from netflix_data_project.dataset import load_data
from netflix_data_project.explore import inspect_data
from netflix_data_project.features import clean_data
from netflix_data_project.features import save_clean_data
from netflix_data_project.features import movies_vs_tv_analysis
from netflix_data_project.plots import plot_movies_vs_tv, plot_release_years
from netflix_data_project.features import release_year_analysis
from netflix_data_project.features import country_analysis
from netflix_data_project.plots import plot_country_analysis
from netflix_data_project.features import genre_analysis
from netflix_data_project.plots import plot_genre_analysis  






def main():

    
    # Load dataset
    df = load_data()

    print("Dataset Loaded Successfully\n")

    # Inspect original data
    print("Original Dataset Info:")
    inspect_data(df)

    # Clean data
    print("\nCleaning Dataset...\n")

    df = clean_data(df)

    print("Cleaning Completed\n")

    # Inspect cleaned data
    print("Cleaned Dataset Info:")
    inspect_data(df)
    # Save cleaned dataset
    save_clean_data(df)
   
    # Analysis
    counts = movies_vs_tv_analysis(df)

    # Plot
    plot_movies_vs_tv(counts)
    # Release year analysis
    yearly_counts = release_year_analysis(df)
    # Plot release year trends
    plot_release_years(yearly_counts)
    # Country analysis
    country_counts = country_analysis(df)
    # Plot country analysis
    plot_country_analysis(country_counts)
    # Genre analysis
    genre_counts = genre_analysis(df)
    # Plot genre analysis
    plot_genre_analysis(genre_counts)






if __name__ == "__main__":
    main()