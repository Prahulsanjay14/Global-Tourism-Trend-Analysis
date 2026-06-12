# 🌍 Global Tourism Trend Analysis

Analysis of international tourism data across 20 countries and 7 regions (2000–2025, 150,000 records) using **Hadoop MapReduce** for big-data processing and an interactive **Streamlit + Plotly** dashboard for visualization.

## Overview

This project processes a large-scale global tourism dataset through a Hadoop MapReduce pipeline to aggregate tourist arrivals by country, then presents the results — along with deeper trend, regional, and economic analysis — through an interactive Python dashboard.

## Features

- Hadoop MapReduce job aggregating total tourist arrivals per country
- Year-range, region, and country filters
- Tourist arrival and revenue/expenditure trend analysis
- Regional revenue and GDP contribution insights
- Country performance rankings and bubble-chart comparisons
- Employment trends and regional arrival share
- Sortable country summary table

## Tech Stack

- Python, Pandas, Plotly, Streamlit
- Java, Hadoop MapReduce
- VMware (development environment)

## Architecture

```
global_tourism_150k.csv
        ↓
  TourismMapper.java  (emits Country → Tourist_Arrivals)
        ↓
  TourismReducer.java (sums arrivals per country)
        ↓
  hadoop/output/part-r-00000
        ↓
  Streamlit Dashboard (streamlit_app/app.py)
        ↓
  Interactive Visualizations
```

## Project Structure

```
Global-Tourism-Trend-Analysis/
│
├── data/
│   └── global_tourism_150k.csv
│
├── hadoop/
│   ├── src/
│   │   ├── Driver.java
│   │   ├── TourismMapper.java
│   │   └── TourismReducer.java
│   ├── output/
│   │   └── part-r-00000
│   ├── tourism.jar
│   └── run_commands.txt
│
├── streamlit_app/
│   └── app.py
│
├── output/
│   └── tourism_output.csv
│
├── screenshots/
│
├── requirements.txt
├── README.md
└── .gitignore
```

## How to Run

### 1. Hadoop MapReduce (inside VM with Hadoop installed)

See [`hadoop/run_commands.txt`](hadoop/run_commands.txt) for the full sequence:

```bash
javac -classpath $(hadoop classpath) -d build hadoop/src/*.java
jar -cvf tourism.jar -C build .
hdfs dfs -put data/global_tourism_150k.csv /tourism/input
hadoop jar tourism.jar Driver /tourism/input /tourism/output
```

### 2. Streamlit Dashboard

```bash
pip install -r requirements.txt
cd streamlit_app
streamlit run app.py
```

## Results

- Dataset: 150,000 records across 20 countries and 7 regions (2000–2025)
- Total tourist arrivals analyzed: ~7.88 million
- Total tourism revenue: ~$15.76 trillion
- Average GDP contribution from tourism: ~7.5%
- Top country by revenue: Thailand

## Sample MapReduce Output

| Country | Total Arrivals |
|---------|----------------|
| Germany | 398,327 |
| India   | 384,386 |
| Italy   | 397,665 |
| Japan   | 400,104 |

## Screenshots

Add dashboard screenshots to the `screenshots/` folder and reference them here.

## Upload to GitHub

```bash
git init
git add .
git commit -m "Initial commit: Global Tourism Trend Analysis"
git branch -M main
git remote add origin <your-repository-link>
git push -u origin main
```
