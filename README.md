# 📊 Logger-Project: Automated Log Generation, Data Processing & Web Scraping

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-150458?logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-Scientific%20Computing-013243?logo=numpy&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-Visualization-11557c)
![Status](https://img.shields.io/badge/Status-Active-success)

An end-to-end Python data pipeline project designed for *synthetic log generation, **automated log parsing & statistical analysis, **time-series visualization, and **structured web scraping*.

---

## 🏗️ Project Architecture & Data Flow

GitHub natively renders the workflow diagram below showing how raw events are generated, cleaned, analyzed, and visualized:

```mermaid
flowchart TD
    A[Log_Genrator.py / write_logs_to_file] -->|Generates 200+ synthetic events| B[(generated_logs.txt)]
    B -->|Reads & parses timestamps| C[Data_processing.py: load_and_process_logs]
    C -->|Pandas Time-Indexed DataFrame| D[analyze_data]
    C -->|Resampled Daily Frequency| E[visualize_data]
    D -->|Outputs Summary Metrics| F[Console Statistical Report]
    E -->|Plots Time-Series Trend| G[Matplotlib Line Chart]
    H[webScrapper.py] -->|Extracts & structures web data| I[(scraped_data.json)]
