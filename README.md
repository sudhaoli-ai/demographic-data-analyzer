# Demographic Data Analyzer

This freeCodeCamp project uses pandas to analyze education, earnings, occupations, and working hours in the 1994 U.S. Census data. Each row represents one person in the dataset. For questions about earnings, the analyzer calculates the percentage earning over $50,000 within each specified group.

## Run the analysis and tests

From the project folder, run these commands with Python 3.11 or 3.12.

```sh
python -m pip install -r requirements.txt
python main.py
```

To use the results in Python, call `calculate_demographic_data(print_data=False)` from `demographic_data_analyzer.py`. The function returns a dictionary that includes a pandas Series of race counts.

The dataset and unit tests are included with the [freeCodeCamp starter](https://github.com/freeCodeCamp/boilerplate-demographic-data-analyzer). The census data is from the [UCI Adult dataset](https://archive.ics.uci.edu/dataset/2/adult).
