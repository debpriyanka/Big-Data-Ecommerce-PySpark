# Big Data Analytics for E-Commerce Using PySpark

## Project Overview

This project focuses on analyzing a large-scale e-commerce transaction dataset using **Apache PySpark**. The objective is to extract meaningful business insights from historical retail transactions, understand customer purchasing behaviour, identify popular products, analyze sales trends, and generate product recommendations.

The project also includes an interactive **Streamlit dashboard** with Plotly visualizations to present the analysis results in an easy-to-understand format.

The analysis uses historical retail data from 2010–2011. It is not a real-time analytics system.

## Student Details

- **Name:** Priyanka Deb
- **Register Number:** 25PG00072
- **Programme:** M.Sc. Data Science – 3rd Semester
- **Subject:** Big Data Systems (DAT507)
- **Guide:** Dr. Bhanu K.N.

## Technologies Used

- Python
- Apache PySpark
- Google Colab
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Streamlit
- Plotly
- GitHub

## Dataset

**Dataset:** UCI Online Retail Dataset

The dataset contains transactional records from a UK-based online retail business between December 2010 and December 2011.

Important columns include:

- InvoiceNo
- StockCode
- Description
- Quantity
- InvoiceDate
- UnitPrice
- CustomerID
- Country

The original dataset contains approximately 541,909 transaction records.

## Project Workflow

1. Dataset collection and loading.
2. Data exploration and understanding.
3. Data cleaning and preprocessing.
4. Handling missing values and duplicate records.
5. Removing cancelled and invalid transactions.
6. Feature engineering and sales calculations.
7. Exploratory Data Analysis (EDA).
8. Monthly and hourly sales analysis.
9. Product and country-wise sales analysis.
10. Customer segmentation using RFM analysis and K-Means clustering.
11. Market Basket Analysis using the FP-Growth algorithm.
12. Generating product recommendations.
13. Exporting analytical results as CSV files.
14. Building an interactive Streamlit dashboard.

## Key Analysis and Results

| Metric | Result |
|---|---:|
| Original records | 541,909 |
| Cleaned transaction records | 524,878 |
| Total revenue | £10,642,110.80 |
| Total invoices | 19,960 |
| Total units sold | 5,572,420 |
| Identified customers | 4,338 |
| Unique products | 3,922 |

### Customer Segmentation

RFM analysis was used to understand customer purchasing behaviour.

The K-Means algorithm was applied to segment customers into two groups based on their RFM characteristics.

- Cluster 0: Lower-frequency and lower-monetary-value customers.
- Cluster 1: More recently active customers with higher purchase frequency and monetary value.

### Market Basket Analysis

The FP-Growth algorithm was used to identify frequently purchased product combinations and association rules.

- Number of baskets: 18,277
- Minimum support: 0.02
- Minimum confidence: 0.30
- Frequent itemsets: 470
- Association rules: 217

Association rules were evaluated using support, confidence, and lift.

### Product Recommendation

Product recommendations were generated using the discovered purchasing patterns. The dashboard presents purchased products and recommended products, with product codes and descriptions where available.

## Interactive Streamlit Dashboard

The project includes a Streamlit dashboard developed using Python and Plotly.

The dashboard contains six main sections:

### 1. Executive Overview
- Total revenue
- Total invoices
- Total units sold
- Identified customers
- Monthly revenue overview
- Country-wise sales overview

### 2. Sales Intelligence
- Monthly revenue analysis
- Monthly quantity analysis
- Month selection filter
- Hourly invoice analysis
- Hourly revenue analysis

### 3. Product & Market
- Top-selling products
- Revenue contribution by top countries
- Country-wise sales distribution

### 4. Customer Segmentation
- Customer cluster distribution
- Cluster-wise customer analysis
- Average recency, frequency, and monetary value
- Revenue contribution by customer segment

### 5. Market Basket Analysis
- Frequent itemsets
- Association rules
- Support, confidence, and lift values
- Product codes displayed with product descriptions where available

### 6. Recommendation Explorer
- Purchased products
- Recommended products
- Product codes and descriptions where available
- Recommendation results from the FP-Growth analysis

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

## How to Run the Project

### Part 1: Run the PySpark Notebook

1. Open the Google Colab notebook.
2. Upload the Online Retail dataset when prompted.
3. Execute the notebook cells in sequence.
4. Review the data preprocessing, analysis, clustering, and recommendation results.
5. Export the generated CSV files for the dashboard.

### Part 2: Run the Streamlit Dashboard

**Step 1: Open the dashboard folder**

Open the `Ecommerce_Dashboard` folder in Visual Studio Code.

**Step 2: Install the required libraries**

```bash
pip install streamlit pandas plotly
```

**Step 3: Run the application**

```bash
streamlit run app.py
```

**Step 4: Open the dashboard**

Streamlit will provide a local URL, usually:

```text
http://localhost:8501
```

Open this URL in your browser to explore the dashboard.

Make sure all exported CSV files are present in the same folder as `app.py`.

## Conclusion

This project demonstrates how Apache PySpark can be used to process and analyze large-scale e-commerce transaction data. It combines data preprocessing, exploratory analysis, customer segmentation, market basket analysis, and product recommendation techniques.

The interactive Streamlit dashboard makes the analytical results easier to explore and understand through visualizations and filters.

Overall, the project demonstrates the application of Big Data technologies and data science techniques to support business decision-making in the e-commerce domain.

## Author

**Priyanka Deb**  
M.Sc. Data Science – 3rd Semester  
Register Number: 25PG00072

**GitHub Repository:**  
https://github.com/debpriyanka/Big-Data-Ecommerce-PySpark

**Google Colab Notebook:**  
https://colab.research.google.com/github/debpriyanka/Big-Data-Ecommerce-PySpark/blob/main/Ecommerce_BigData_Analytics_PySpark.ipynb
