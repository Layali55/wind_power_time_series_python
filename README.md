<<<<<<< HEAD
## Wind Power Generation Time Series Analysis (Python)

## Overview
A small, reproducible time-series analysis project using wind power generation data. The workflow includes parsing timestamps, exploratory plots, rolling statistics, and summary metrics.

## Goal
- Analyze wind power generation time-series behavior (variability, trends, distribution).
- Produce clean, shareable figures and a short report-style summary.

## Methods
- Load CSV and parse timestamps.
- Generate a time-series plot.
- Compute rolling means (24h and 7d) to highlight short-term vs long-term behavior.
- Plot the distribution (histogram) and report summary statistics (mean, std, percentiles).

## Tools
- Python
- NumPy, Pandas, Matplotlib

## Project Structure
- `src/make_sample.py` generates `data/sample.csv` from the OPSD file.
- `src/main.py` runs the analysis and saves plots to `figures/`.
- `figures/` contains output plots.
- `results_stats.txt` stores summary metrics.

## Outputs
- figures/time_series.png
- figures/rolling_windows.png
- figures/distribution.png
- results_stats.txt
- figures/cleaning_before_after.png
- figures/origin_wind_publication.png
- sql/queries.sql

## Results (Sample Summary)
- Rows analyzed: 500 (hourly samples)
- Missing values: 0
- Mean generation: 14,778.31 MW
- Std (variability): 9,467.08 MW
- 5th–95th percentile range: 870.75 MW to 28,399.15 MW
- Min / Max: 338.00 MW / 30,155.00 MW

Interpretation: The time series shows high variability in wind generation, with large swings between low and high output periods.

## Validation
- Timestamps are parsed as datetimes and sorted chronologically.
- Basic sanity checks are reported (missing count, min/max, percentiles).

## Data Source
- Open Power System Data (OPSD) “Time series” data package:
https://data.open-power-system-data.org/time_series/
- Includes SQL query examples and an Origin publication-style figure.

Note: The full OPSD CSV is not included in this repository due to size. This repo uses a small sample (`data/sample.csv`) for reproducibility.

## What I Learned
- Loading and parsing time-series data in Pandas.
- Using rolling statistics to summarize variability.
- Producing reproducible plots and a concise technical summary.
=======
# wind_power_time_series_python
>>>>>>> 3313c8b7cd1758b2f3a48b2e2bc4c9a799e9d992
