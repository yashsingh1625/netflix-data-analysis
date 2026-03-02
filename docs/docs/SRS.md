# Software Requirements Specification (SRS)
## Project: Netflix Data Analysis

--------------------------------------------

## 1. Introduction

### 1.1 Purpose

The purpose of this project is to analyze the Netflix dataset using Python.

This project will extract useful insights such as:

- Movies vs TV Shows distribution
- Release trends over the years
- Country-wise content production
- Genre distribution
- Duration analysis

The project will follow a structured and professional Machine Learning workflow.

--------------------------------------------

### 1.2 Scope

The system will:

- Load the Netflix dataset
- Inspect the dataset
- Clean the data
- Analyze the data
- Generate visualizations
- Save processed data

The project will run locally using Python and VS Code.

No web interface is required.

--------------------------------------------

### 1.3 Definitions

Dataset:
Netflix titles CSV file.

Raw Data:
Original dataset before cleaning.

Processed Data:
Cleaned dataset after preprocessing.

Analysis:
Extracting useful insights from data.

Visualization:
Charts and graphs.

--------------------------------------------

## 2. Overall Description

### 2.1 Product Perspective

This project is a standalone data analysis system that runs locally on a computer.

The system reads a CSV dataset and produces:

- Insights
- Charts
- Cleaned dataset

--------------------------------------------

### 2.2 Product Functions

The system will perform the following tasks:

1. Load dataset
2. Inspect dataset
3. Clean data
4. Analyze data
5. Generate charts
6. Save results

--------------------------------------------

### 2.3 User Characteristics

The user should have:

- Basic Python knowledge
- Basic VS Code knowledge

--------------------------------------------

### 2.4 Operating Environment

Operating System:

- Windows
- Mac
- Linux

Software:

- Python 3.x
- VS Code

Libraries:

- Pandas
- Matplotlib
- Seaborn

--------------------------------------------

## 3. Functional Requirements

### FR1 Dataset Loading

The system shall load the dataset from:

data/raw/netflix_titles.csv

Output:

Dataset stored in a Pandas DataFrame.

--------------------------------------------

### FR2 Data Inspection

The system shall:

- Display first rows
- Display dataset shape
- Display column names
- Display data types
- Display missing values

--------------------------------------------

### FR3 Data Cleaning

The system shall:

- Handle missing values
- Clean columns if required
- Fix data types if required

Output file:

data/processed/cleaned.csv

--------------------------------------------

### FR4 Data Analysis

The system shall analyze:

1. Movies vs TV Shows

- Number of Movies
- Number of TV Shows

2. Release Trends

- Number of releases per year

3. Country Analysis

- Top countries producing content

4. Genre Analysis

- Most common genres

5. Duration Analysis

- Movie durations
- TV Show seasons

--------------------------------------------

### FR5 Data Visualization

The system shall generate charts such as:

- Bar charts
- Line charts
- Count plots

Charts will be saved in:

reports/figures/

--------------------------------------------

### FR6 Data Storage

The system shall save:

Processed dataset:

data/processed/cleaned.csv

Generated charts:

reports/figures/

--------------------------------------------

## 4. Non Functional Requirements

### NFR1 Performance

The system should run within a few seconds.

--------------------------------------------

### NFR2 Usability

The project shall run using:

python run.py

--------------------------------------------

### NFR3 Maintainability

The project shall use modular code structure.

Example modules:

- dataset.py
- features.py
- plots.py

--------------------------------------------

### NFR4 Reliability

The system shall run without errors if the dataset exists.

--------------------------------------------

### NFR5 Portability

The project shall run on:

- Windows
- Mac
- Linux

--------------------------------------------

## 5 Dataset Description

Dataset Name:

netflix_titles.csv

Dataset Location:

data/raw/

Dataset Format:

CSV

--------------------------------------------

### Dataset Columns

show_id
type
title
director
cast
country
date_added
release_year
rating
duration
listed_in
description

--------------------------------------------

## 6 Output

### Processed Dataset

data/processed/cleaned.csv

--------------------------------------------

### Visualizations

reports/figures/

--------------------------------------------

## 7 Assumptions

- Dataset file exists
- Dataset format is correct
- Required libraries are installed

--------------------------------------------

## 8 Limitations

- No real-time data
- No machine learning model
- No web application

--------------------------------------------