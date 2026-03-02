import streamlit as st
import matplotlib.pyplot as plt

from netflix_data_project.dataset import load_data
from netflix_data_project.features import clean_data


st.set_page_config(
    page_title="Netflix Dashboard",
    layout="wide"
)


st.title("Netflix Data Analysis Dashboard")


# Load Data
df = load_data()
df = clean_data(df)


# ---------------- SIDEBAR FILTERS ----------------

st.sidebar.header("Filters")


# Type Filter
type_option = st.sidebar.selectbox(
    "Select Type",
    ["All", "Movie", "TV Show"]
)

if type_option != "All":
    df = df[df["type"] == type_option]


# Year Filter
min_year = int(df["release_year"].min())
max_year = int(df["release_year"].max())

year_option = st.sidebar.slider(
    "Year Range",
    min_year,
    max_year,
    (min_year, max_year)
)

df = df[
    (df["release_year"] >= year_option[0]) &
    (df["release_year"] <= year_option[1])
]


# Country Filter
country_list = ["All"] + sorted(list(df["country"].unique()))

country_option = st.sidebar.selectbox(
    "Select Country",
    country_list
)

if country_option != "All":
    df = df[df["country"] == country_option]


# Search Title
search_title = st.sidebar.text_input("Search Title")

if search_title != "":
    df = df[
        df["title"].str.contains(search_title, case=False)
    ]


# ---------------- MAIN DASHBOARD ----------------

st.header("Dataset Information")

st.write("Total Shows:", len(df))


# Download Button

csv = df.to_csv(index=False)

st.download_button(
    "Download Filtered Data",
    csv,
    "filtered_netflix_data.csv",
    "text/csv"
)


st.header("Dataset Preview")

st.dataframe(df.head(20))


# ---------------- CHARTS ----------------

col1, col2 = st.columns(2)


# Movies vs TV

with col1:

    st.subheader("Movies vs TV Shows")

    counts = df["type"].value_counts()

    fig1, ax1 = plt.subplots()

    counts.plot(kind="bar", ax=ax1)

    st.pyplot(fig1)


# Release Trends

with col2:

    st.subheader("Release Trends")

    yearly = df["release_year"].value_counts().sort_index()

    fig2, ax2 = plt.subplots()

    yearly.plot(ax=ax2)

    st.pyplot(fig2)


# Country Analysis

col3, col4 = st.columns(2)


with col3:

    st.subheader("Top Countries")

    countries = df["country"].value_counts().head(10)

    fig3, ax3 = plt.subplots()

    countries.plot(kind="bar", ax=ax3)

    st.pyplot(fig3)


# Genre Analysis

with col4:

    st.subheader("Top Genres")

    genres = df["listed_in"].value_counts().head(10)

    fig4, ax4 = plt.subplots()

    genres.plot(kind="bar", ax=ax4)

    st.pyplot(fig4)


# ---------------- EXTRA ANALYSIS ----------------


st.header("Top Directors")

directors = df["director"].value_counts().head(10)

fig5, ax5 = plt.subplots()

directors.plot(kind="bar", ax=ax5)

st.pyplot(fig5)


st.header("Ratings Distribution")

ratings = df["rating"].value_counts()

fig6, ax6 = plt.subplots()

ratings.plot(kind="bar", ax=ax6)

st.pyplot(fig6)