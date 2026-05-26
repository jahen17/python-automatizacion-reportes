# Python Automation Reports

Python automation project for reading, processing and generating basic business reports from CSV data.

This repository was created as part of my software engineering portfolio to demonstrate basic Python scripting, file handling and report generation.

---

## Project Overview

This project uses a fictional sales dataset from a technology store called **TechStore**.

The script reads a CSV file, processes the sales data, calculates business metrics and exports a processed report with completed sales.

---

## Technologies Used

- Python
- CSV module
- pathlib
- Git & GitHub

---

## Project Structure

```txt
python-automatizacion-reportes/
│
├── data/
│   ├── sales_data.csv
│   └── processed_sales_report.csv
│
├── src/
│   └── sales_report.py
│
├── docs/
│   └── project-description.md
│
├── .gitignore
└── README.md
```

---

## Input Dataset

The input file is located at:

```txt
data/sales_data.csv
```

It contains sales records with the following fields:

- order_id
- customer_name
- city
- product
- category
- quantity
- unit_price
- order_status

---

## Output Report

The script generates:

```txt
data/processed_sales_report.csv
```

This file contains completed sales and includes a calculated column:

```txt
total_sale
```

---

## Features

- Read CSV data
- Convert numeric fields
- Calculate total sale per order
- Filter completed sales
- Calculate total revenue
- Calculate revenue by category
- Calculate revenue by city
- Identify best-selling products by quantity
- Export processed report as CSV
- Display report summary in console

---

## How to Run

Clone the repository:

```bash
git clone https://github.com/jahen17/python-automatizacion-reportes.git
```

Enter the project folder:

```bash
cd python-automatizacion-reportes
```

Run the script:

```bash
python src/sales_report.py
```

If `python` does not work on Windows, use:

```bash
py src/sales_report.py
```

---

## Example Console Output

```txt
TECHSTORE SALES REPORT
======================
Total orders: 10
Completed orders: 8
Total revenue: S/ 6775.00

Revenue by Category
-------------------
Laptops: S/ 5000.00
Monitors: S/ 650.00
Printers: S/ 420.00
Accessories: S/ 375.00
Audio: S/ 230.00

Revenue by City
---------------
Trujillo: S/ 3150.00
Lima: S/ 3060.00
Arequipa: S/ 510.00

Best-Selling Products by Quantity
---------------------------------
USB-C Hub: 3
Mouse Logitech M170: 3
Laptop Lenovo IdeaPad: 2
Monitor Samsung 24: 1
Gaming Headset HyperX: 1
HP Ink Printer: 1
```

---

## Learning Goals

Through this project, I practiced:

- Python file handling
- Reading CSV files
- Data transformation
- Basic data analysis
- Report generation
- Exporting processed information
- Organizing a Python project for GitHub

---

## Author

**Henry Jaredt Montes Ramos**  
Software Engineering Student  
Lima, Peru

LinkedIn: [Henry Jaredt Montes Ramos](https://www.linkedin.com/in/henry-jaredt-montes-ramos-33835327a)

---

## Status

Completed as a first version for portfolio purposes. Future improvements may include Excel export, charts, command-line arguments and automated PDF reports.