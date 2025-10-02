
# CORD-19 Research Paper Explorer Documentation

## Project Overview

This project implements a complete data science workflow, starting with the efficient handling of a large dataset (the 1.5 GB CORD-19 `metadata.csv`), moving through detailed statistical analysis, and culminating in an interactive web dashboard built with **Streamlit**.

The main objective is to **extract and visualize key publication trends and research topics** within the COVID-19 scientific literature.

| Component | Goal | Key Tools Used |
| :--- | :--- | :--- |
| **Part 1 & 2** | Efficiently load, clean, and prepare the massive dataset. | `pandas`, **Efficient Loading** (`usecols`) |
| **Part 3** | Conduct statistical analysis, identify top contributors, and generate static visualizations. | `pandas`, `matplotlib`, `wordcloud` |
| **Part 4** | Build a dynamic and interactive web application for data presentation. | `Streamlit` |

-----

## Setup and Prerequisites

To run this project, ensure you have a clean environment and the necessary dependencies.

### 1\. Environment Setup

It's crucial to work within your virtual environment (`venv`).

```bash
# 1. Activate your environment (from the project root directory)
source venv/bin/activate
```

### 2\. Required Libraries

Install all necessary libraries in one step:

```bash
pip install pandas numpy matplotlib wordcloud streamlit
```

### 3\. Data Path Configuration (Critical)

The data loading script relies on the absolute path of the `metadata.csv` file, which was found in the hidden **KaggleHub cache**. This path is configured in the analysis script.

The confirmed path for the data file is:

```
/home/chima/.cache/kagglehub/datasets/allen-institute-for-ai/CORD-19-research-challenge/versions/111/metadata.csv
```

-----

## How to Run the Project

The project should be executed in two sequential stages.

### Stage 1: Data Processing and Static Analysis (`analysis.py`)

This stage executes all data loading, cleaning, and static visualization tasks.

1.  **Code File:** `analysis.py` (or your combined script).

2.  **Run Command:**

    ```bash
    python analysis.py
    ```

**Expected Output:**

  * Prints summaries of the large dataset (row count, column types).
  * Generates four static plots displayed in separate windows (e.g., Publications by Year, Top Journals).
  * Creates a crucial intermediate file: **`cleaned_metadata.csv`**, which the Streamlit app uses.

### Stage 2: Interactive Web Application (`app.py`)

This stage launches the final interactive dashboard.

1.  **Code File:** `app.py`.

2.  **Run Command:**

    ```bash
    streamlit run app.py
    ```

**Expected Result:**

  * A new browser tab will open, displaying the "CORD-19 Data Explorer" dashboard.
  * The **interactive sidebar** allows users to dynamically filter the charts by selecting a year range.

-----

## Data Cleaning & Efficiency Notes

Handling the 1.5 GB file required careful strategy:

  * **Targeted Loading (Efficiency):** We used the `usecols` argument in `pd.read_csv()` to load only the 7 necessary columns (`title`, `abstract`, `journal`, etc.), dramatically reducing the file's memory footprint during processing.
  * **Missing Data Strategy:** Instead of dropping records with missing metadata (like `abstract` or `journal`), we filled them with clear placeholders (`'No Abstract Available'`, `'Unknown Journal'`). This ensures we retain the maximum number of records for accurate time-series analysis.
  * **Date Normalization:** The `publish_time` column, which contained varied date formats, was normalized using `pd.to_datetime(..., errors='coerce')` to prevent errors and ensure consistent year extraction.

-----

## Key Analysis Findings

The analysis reveals the historical arc of COVID-19 research:

  * **Publication Surge:** The visualizations strongly confirm an **unprecedented rapid increase** in paper output, with the vast majority of publications concentrated in **2020 and 2021**.
  * **Top Contributors:** The analysis of the `journal` and `source_x` fields highlights the critical role of both established **high-impact medical journals** and rapid dissemination via **pre-print servers** during the crisis.
  * **Thematic Focus (Word Cloud):** The Word Cloud confirms that titles primarily focus on core public health, viral, and clinical terms, such as **'patient,' 'risk,' 'treatment,'** and **'infection.'**