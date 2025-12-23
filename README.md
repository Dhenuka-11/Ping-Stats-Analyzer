# Ping Stats Analyzer

## Overview
Ping Stats Analyzer is a Python tool designed to perform multiple ping tests to a target host, collect latency data, and generate statistical metrics. It provides insights into network performance, detects connectivity issues, and measures latency variations.

## Features
- Perform multiple ping attempts with configurable delay between runs
- Calculate per-run statistics: minimum, maximum, average, and median latency
- Save results in JSON format for further analysis
- Optional visualization of latency as PDF boxplots
- Support for loading precomputed results for analysis

## Installation
Install the required Python dependencies using pip:

```bash
pip install -r requirements.txt
Usage
Perform ping tests
python pingstats.py -t <target_host> -n <number_of_runs> -d <delay_between_runs> -o results.json -g latency_plot.pdf
Example:

python pingstats.py -t example.com -n 5 -d 2 -o results.json -g latency_plot.pdf
Load precomputed results (optional)
python pingstats.py --test <folder_with_outputs> -o results.json -g latency_plot.pdf

Outputs

results.json: Structured latency data and statistics

latency_plot.pdf: Boxplot visualization of latency per attempt (ignored in Git)
