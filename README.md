# Sales Data Analysis Using Python

A beginner-friendly data analytics portfolio project using Python, Pandas, and Matplotlib. 
It demonstrates how to inspect and clean order data, calculate business KPIs, compare product and regional revenue, and visualize monthly sales trends.

## Dataset

`data/sales_data.csv` contains 850 **synthetic practice records** covering January 2024–December 2025. 
It includes order dates, regions, sales channels, products, quantities, unit prices, discounts, and revenue in INR. 
A few intentional data-quality issues are included so the cleaning steps can be demonstrated. This is not real company/customer data.

## Questions explored

- What is the total revenue, number of unique orders, and quantity sold?
- Which products generate the most revenue?
- Which regions contribute the most revenue?
- How does revenue change month by month?
- What data-quality issues need to be handled before analysis?

## Tools

- Python
- Pandas
- Matplotlib

## How to run

1. Install Python 3.10+.
2. Open a terminal in this project folder.
3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Run the script:

   ```bash
   python sales_analysis.py
   ```

The cleaned dataset, summary CSV files, and charts are saved in the `outputs/` folder.

## Project structure

```text
python-sales-data-analysis/
├── data/
│   └── sales_data.csv
├── outputs/
│   ├── cleaned_sales_data.csv
│   ├── revenue_by_product.csv
│   ├── revenue_by_region.csv
│   ├── monthly_revenue.csv
│   ├── revenue_by_product.png
│   ├── revenue_by_region.png
│   └── monthly_revenue_trend.png
├── sales_analysis.py
├── requirements.txt
└── README.md
```

## Notes

This project was prepared for learning and portfolio practice.
The dataset is synthetic, so findings should not be represented as real business results.
Before publishing, run the script yourself, review the outputs, and be ready to explain each step.
