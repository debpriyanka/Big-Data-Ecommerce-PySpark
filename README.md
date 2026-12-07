# Big-Data-Ecommerce-PySpark
Big Data Analytics for E-Commerce using Apache Spark and PySpark.
# Big Data Analytics for E-Commerce Using PySpark

An end-to-end Big Data Analytics project using **Apache Spark, PySpark, Python, and Streamlit** to analyze online retail transactions, understand customer purchasing behaviour, and generate product recommendations.

## Project Overview

This project uses the UCI Online Retail dataset to perform large-scale data processing and business analytics.

The project includes:
- Data cleaning and preprocessing using PySpark
- Exploratory Data Analysis (EDA)
- Sales and product performance analysis
- RFM-based customer analysis
- Customer segmentation using K-Means clustering
- Market Basket Analysis using FP-Growth
- Association rule generation
- Product recommendation analysis
- Interactive dashboard development using Streamlit and Plotly

## Technologies Used

- Python
- Apache Spark
- PySpark
- Google Colab
- Pandas
- Matplotlib
- Plotly
- Streamlit
- UCI Online Retail Dataset

## Project Architecture

1. Dataset collection
2. Data loading and inspection
3. Data cleaning and preprocessing
4. Feature engineering
5. Exploratory Data Analysis
6. RFM customer analysis
7. K-Means customer segmentation
8. FP-Growth frequent itemset mining
9. Association rule generation
10. Product recommendation generation
11. Interactive dashboard visualization using Streamlit

## Dataset

**UCI Online Retail Dataset**

Source: https://doi.org/10.24432/C5BW33

The original dataset contains 541,909 transaction records and 8 attributes.

After preprocessing, 524,878 cleaned sales records were retained.

## Key Analysis and Results

### 1. Data Analysis

- Initial records: 541,909
- Cleaned sales records: 524,878
- Total revenue: £10,642,110.80
- Total units sold: 5,572,420
- Identified customers: 4,338
- Unique products: 3,922

### 2. Customer Segmentation

RFM analysis was performed using:
- Recency
- Frequency
- Monetary Value

K-Means clustering was applied to segment customers.

- Selected clusters: 2
- Best silhouette score: 0.6235

### 3. Market Basket Analysis

The FP-Growth algorithm was used to identify frequently purchased products and generate association rules.

- Shopping baskets analyzed: 18,277
- Minimum support: 0.02
- Minimum confidence: 0.30
- Frequent itemsets generated: 470
- Association rules generated: 217

Association rules were analyzed using support, confidence, and lift.

## Interactive Dashboard

An interactive dashboard was developed using **Streamlit and Plotly** to present the analytical results.

The dashboard contains six sections:

1. **Sales Overview** – Revenue, invoices, transactions, units sold, customers, and products.
2. **Sales Trends** – Monthly revenue and hourly sales analysis.
3. **Product Analysis** – Top-selling products and country-wise revenue.
4. **Customer Segmentation** – K-Means cluster analysis and customer segment details.
5. **Market Basket Analysis** – Frequent itemsets and association rules.
6. **Recommendations** – Product recommendation results for selected invoices.

The dashboard uses the CSV outputs generated from the PySpark analysis.

**Note:** This is a historical analytics dashboard based on the Online Retail dataset, not a live real-time sales monitoring system.

## Project Structure

```text
Big-Data-Ecommerce-PySpark/
│
├── Ecommerce_BigData_Analytics_PySpark.ipynb
├── README.md
│
└── Ecommerce_Dashboard/
    ├── app.py
    ├── business_summary.csv
    ├── monthly_sales.csv
    ├── hourly_sales.csv
    ├── country_sales.csv
    ├── top_products.csv
    ├── customer_segments.csv
    ├── cluster_summary.csv
    ├── frequent_itemsets.csv
    ├── association_rules.csv
    └── recommendations.csv
```

## How to Execute the PySpark Notebook

1. Open the notebook using Google Colab.
2. Select Runtime → Run all.
3. Allow the required dependencies to install.
4. Execute all cells sequentially.
5. Review the generated analysis, tables, and visualizations.

## How to Run the Streamlit Dashboard

1. Download or clone the project.
2. Open the dashboard folder in VS Code.
3. Install the required libraries:

```bash
pip install streamlit pandas plotly
```

4. Run the following command in the terminal:

```bash
streamlit run app.py
```

5. Open the local URL displayed in the terminal to view the interactive dashboard.

Ensure that all required CSV files are placed in the same folder as `app.py`.

## Repository

GitHub: https://github.com/debpriyanka/Big-Data-Ecommerce-PySpark

## Author

**Priyanka Deb**

M.Sc. Data Science – 3rd Semester

Big Data Systems (DAT507)

Register Number: 25PG00072
