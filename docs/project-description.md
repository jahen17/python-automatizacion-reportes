# Project Description - Python Automation Reports

This project is a basic Python automation exercise focused on reading, processing and generating reports from CSV data.

## Context

The project uses a fictional sales dataset from a technology store called **TechStore**.

The script reads sales records from a CSV file, processes the information, calculates business metrics and exports a cleaned report with completed sales.

## Main Objective

The objective of this project is to practice Python applied to simple business automation tasks, such as:

- Reading CSV files
- Cleaning and transforming data
- Calculating totals and metrics
- Grouping information by category and city
- Generating a processed CSV report
- Organizing code in a clear and reusable way

## Input File

```txt
data/sales_data.csv

This file contains raw sales data with the following columns:

Column	Description
order_id	Order identifier
customer_name	Customer full name
city	Customer city
product	Product name
category	Product category
quantity	Quantity purchased
unit_price	Unit price of the product
order_status	Order status
Output File
data/processed_sales_report.csv

This file is generated automatically by the Python script and includes only completed sales with an additional calculated column:

total_sale
Metrics Generated

The script calculates:

Total number of orders
Number of completed orders
Total revenue
Revenue by category
Revenue by city
Best-selling products by quantity
Learning Purpose

This project was created for portfolio purposes to demonstrate basic Python skills applied to file handling, data processing and report generation.