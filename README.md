# Spacewalks

## Overview

Spacewalks is a Python analysis tool for researchers to generate visualisations and statistical summaries of NASA's extravehicular activity datasets.

## Features

- Generates a CSV table of summary statistics of extravehicular activity
- Generates a line plot ot show the cumulative duration of space walks over time

## Pre-requisites

Spacewalks was developed using Python version 3.12.

To install and run Spacewalks you will need have Python >=3.12 installed. You will also need the following libraries (minimum versions in brackets)

- [NumPy](https://www.numpy.org/) >=2.0.0 - Spacewalk's test suite uses NumPy's statistical functions
- [Matplotlib](https://matplotlib.org/stable/index.html) >=3.0.0  - Spacewalks uses Matplotlib to make plots
- [pytest](https://docs.pytest.org/en/8.2.x/#) >=8.2.0  - Spacewalks uses pytest for testing
- [pandas](https://pandas.pydata.org/) >= 2.2.0 - Spacewalks uses pandas for data frame manipulation

## Install

1. Clone and navigate to the repository

    ```bash
    git clone https://github.com/alexlyttle/spacewalks.git
    cd spacewalks 
    ```

1. Create a Python virtual environment (ensure you are using at least Python 3.12)

    ```bash
    python -m venv venv_spacewalks
    ```

1. Activate the Python virtual environment

    ```bash
    source venv_spacewalks/bin/activate
    ```

1. Install the requirements

    ```bash
    pip install -U pip  # upgrade pip first
    pip install -r requirements.txt
    ```

## Usage

To run the code with the default data,

```bash
python eva_data_analysis.py
```

This produces two files,

- `results/cumulative_eva_graph.png` – a graph of cumulative EVA hours over time
- `results/eva-data.csv` – a CSV file of the cleaned input EVA data

You can also pass your own data and output file name,

```bash
python eva_data_analysis.py INPUT_FILE OUTPUT_FILE
```

where,

- `INPUT_FILE` is a path to the input EVA JSON data file
- `OUTPUT_FILE` is a path to save the output EVA CSV file
