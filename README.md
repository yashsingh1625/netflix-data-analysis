# Netflix Data Analysis Dashboard

![Python](https://img.shields.io/badge/Python-3.9-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-WebApp-red)
![Pandas](https://img.shields.io/badge/Pandas-DataAnalysis-green)
![Status](https://img.shields.io/badge/Project-Complete-brightgreen)

A professional **Data Analysis Dashboard Project** built using **Python and Streamlit**.

This project provides an **interactive web-based analysis of Netflix content** using a clean and modular Machine Learning style architecture.

The dashboard allows users to explore Netflix content using filters and visualizations.

---

## Key Highlights

✔ Interactive Web Dashboard  
✔ Professional ML Project Structure  
✔ Data Cleaning Pipeline  
✔ Modular Code Design  
✔ Interactive Filters  
✔ Multiple Data Analyses  
✔ Download Filtered Dataset  
✔ Professional Documentation

---

## System Architecture


# Dashboard Preview

## Main Dashboard

![Dashboard](static/dashboard.png)

The dashboard provides a complete overview of Netflix content.

It includes:

- Filters
- Graphs
- Dataset Preview
- Analysis Results

---

## Filters System

![Filters](static/filters.png)

Users can filter data using:

- Type (Movie / TV Show)
- Year Range
- Country
- Search Title

Filters update the dashboard in real-time.

---

## Dataset Preview

![Dataset](static/dataset_preview.png)

The dataset viewer allows users to inspect Netflix titles.

This helps understand the raw data.

---

## Advanced Analysis

![Analysis](static/analysis.png)

Extra analysis includes:

- Top Directors
- Ratings Distribution

These provide deeper insights into Netflix content.

---

# Project Objective

The goal of this project is to analyze Netflix content and generate meaningful insights such as:

- Movies vs TV Shows distribution
- Release trends
- Country analysis
- Genre analysis
- Director analysis
- Ratings analysis

---

# Project Workflow

The project was developed step-by-step following a professional workflow.

---

## 1. Project Structure

The project uses a professional Machine Learning structure.

Main folders:
data/
docs/
reports/
netflix_data_project/
static/

### Folder Purpose

data → Dataset storage  
docs → Documentation  
reports → Generated graphs  
netflix_data_project → Source code  
static → Dashboard screenshots

---

## 2. Documentation

### SRS Document

File:
docs/SRS.md

Contains:

- Project requirements
- Dataset description
- Functional requirements
- Outputs

---

### CRISP-DM Methodology

File:
docs/CRISP_DM.md

Defines project lifecycle:

1 Business Understanding  
2 Data Understanding  
3 Data Preparation  
4 Modeling  
5 Evaluation  
6 Deployment

---

## 3. Dataset

Dataset:
netflix_titles.csv

Location:
data/raw/

Dataset contains:

- Title
- Type
- Country
- Genre
- Release Year
- Rating
- Duration

---

## 4. Configuration System

File:
netflix_data_project/config.py


Purpose:

Stores:

- Dataset path
- Output path
- Figures path

This allows easy project maintenance.

---

## 5. Dataset Loading Module

File:
netflix_data_project/dataset.py

Function:
load_data()

Purpose:

- Loads CSV dataset
- Returns DataFrame

---

## 6. Data Inspection Module

File:
netflix_data_project/explore.py

Function:
inspect_data(df)

Purpose:

- Dataset shape
- Column names
- Data types
- Missing values

Helps understand the dataset.

---

## 7. Data Cleaning Pipeline

File:
netflix_data_project/features.py

Function:
clean_data(df)

Cleaning includes:

- Remove missing type rows
- Fill missing country values
- Fill missing director values
- Fill missing cast values

Purpose:

Prepare data for analysis.

---

## 8. Processed Dataset

Function:
save_clean_data(df)

Output:
data/processed/cleaned.csv

Purpose:

Avoid repeated cleaning.

---

## 9. Data Analysis Modules

File:
netflix_data_project/features.py

### Movies vs TV Shows

Function:
movies_vs_tv_analysis(df)

Counts:

- Movies
- TV Shows

---

### Release Year Trends

Function:
release_year_analysis(df)

Shows:

Content growth over years.

---

### Country Analysis

Function:
country_analysis(df)

Shows:

Top content producing countries.

---

### Genre Analysis

Function:
genre_analysis(df)

Shows:

Most common genres.

---

### Director Analysis

Shows:

Top 10 directors.

---

### Ratings Analysis

Shows:

Content ratings distribution.

---

## 10. Visualization System

File:
netflix_data_project/plots.py

Creates:

- Bar charts
- Line charts

Saved in:
reports/figures/

---

## 11. Web Dashboard

File:
app.py

Framework:
Streamlit

Run command:
streamlit run app.py

Dashboard runs in browser.

Example:
http://localhost:8501

---

# Dashboard Features

## Interactive Filters

- Type Filter
- Year Filter
- Country Filter
- Search Title

---

## Data Viewer

Shows filtered dataset.

---

## Visual Analysis

Includes:

- Movies vs TV Shows
- Release Trends
- Country Analysis
- Genre Analysis
- Director Analysis
- Ratings Analysis

---

## Download Feature

Button:
Download Filtered Data

Exports CSV file.

---

# Technologies Used

Python

Pandas

Matplotlib

Streamlit

VS Code

---

# How to Run Project

## Install Libraries
pip install -r requirements.txt

---

## Run Dashboard
streamlit run app.py

---

# Project Structure
NETFLIX-DATA-PROJECT

data/

docs/

reports/
figures/

static/

netflix_data_project/
config.py
dataset.py
explore.py
features.py
plots.py

app.py
README.md
requirements.txt


---

# Key Features

- Professional structure
- Modular code
- Data cleaning pipeline
- Interactive dashboard
- Filters
- Graphs
- Download feature
- Documentation

---

# Future Improvements

- Machine Learning Model
- Recommendation System
- Cloud Deployment
- Live Dataset Updates

---

# Author
YASHASHWI SINGH
Netflix Data Analysis Dashboard

Built using Python and Streamlit.
## Project Organization

```
├── LICENSE            <- Open-source license if one is chosen
├── Makefile           <- Makefile with convenience commands like `make data` or `make train`
├── README.md          <- The top-level README for developers using this project.
├── data
│   ├── external       <- Data from third party sources.
│   ├── interim        <- Intermediate data that has been transformed.
│   ├── processed      <- The final, canonical data sets for modeling.
│   └── raw            <- The original, immutable data dump.
│
├── docs               <- A default mkdocs project; see www.mkdocs.org for details
│
├── models             <- Trained and serialized models, model predictions, or model summaries
│
├── notebooks          <- Jupyter notebooks. Naming convention is a number (for ordering),
│                         the creator's initials, and a short `-` delimited description, e.g.
│                         `1.0-jqp-initial-data-exploration`.
│
├── pyproject.toml     <- Project configuration file with package metadata for 
│                         netflix_data_project and configuration for tools like black
│
├── references         <- Data dictionaries, manuals, and all other explanatory materials.
│
├── reports            <- Generated analysis as HTML, PDF, LaTeX, etc.
│   └── figures        <- Generated graphics and figures to be used in reporting
│
├── requirements.txt   <- The requirements file for reproducing the analysis environment, e.g.
│                         generated with `pip freeze > requirements.txt`
│
├── setup.cfg          <- Configuration file for flake8
│
└── netflix_data_project   <- Source code for use in this project.
    │
    ├── __init__.py             <- Makes netflix_data_project a Python module
    │
    ├── config.py               <- Store useful variables and configuration
    │
    ├── dataset.py              <- Scripts to download or generate data
    │
    ├── features.py             <- Code to create features for modeling
    │
    ├── modeling                
    │   ├── __init__.py 
    │   ├── predict.py          <- Code to run model inference with trained models          
    │   └── train.py            <- Code to train models
    │
    └── plots.py                <- Code to create visualizations
```

--------

