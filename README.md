# Retail Sales Dashboard

An interactive dashboard for exploring Superstore sales data. Filter the data by region, product category, and order date to see how sales and profit change across the business.

## Dashboard

The Streamlit dashboard presents:

- Key metrics: total sales, profit, orders, quantity sold, and average order value
- Monthly sales trends
- Sales by product category and region
- Sales versus profit and a correlation heatmap
- The top 10 products by sales
- A table of the filtered records

## Project structure

```text
.
├── app.py                       # Streamlit dashboard
├── data_analysis.py             # Data cleaning, analysis, and chart generation
├── requirements.txt             # Python dependencies
├── data/
│   ├── Sample_Superstore.csv     # Input dataset
│   └── Cleaned_Superstore.csv    # Cleaned data used by the dashboard
└── screenshots/                 # Generated analysis charts
```

## Getting started

Use Python 3.9 or later.

1. Clone the repository and open its directory.
2. (Recommended) Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   ```

   Windows:

   ```powershell
   .venv\Scripts\Activate.ps1
   ```

   macOS/Linux:

   ```bash
   source .venv/bin/activate
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Start the dashboard:

   ```bash
   streamlit run app.py
   ```

The dashboard loads `data/Cleaned_Superstore.csv`. To regenerate the cleaned dataset and analysis charts from `data/Sample_Superstore.csv`, run:

```bash
python data_analysis.py
```

## Technologies

Python, Streamlit, pandas, Matplotlib, and Seaborn.
