# Spark Lakehouse Analytics Platform

This project contains a lakehouse analytics platform example with bronze, silver, and gold layers.

## Structure

- `notebooks/`
  - `01_bronze_ingestion.py`
  - `02_silver_transformation.py`
  - `03_gold_kpis.py`
- `datasets/`
  - `customers_sample.csv`
  - `orders_sample.csv`
  - `products_sample.csv`
- `screenshots/`
- `requirements.txt`
- `architecture.png`


# PySpark Lakehouse Analytics Platform

## Project Overview

This project implements a modern Lakehouse Analytics Platform using PySpark and Databricks following the Medallion Architecture (Bronze, Silver, Gold layers).

The pipeline ingests raw retail datasets, performs data cleaning and transformations using PySpark, and generates business KPI tables for analytics and reporting.

The project demonstrates modern Data Engineering concepts including:
- PySpark transformations
- Delta tables
- Unity Catalog
- Medallion Architecture
- Window Functions
- Partitioning
- Spark SQL
- Data validation
- Performance optimization

---

# Architecture Diagram

![Architecture Diagram](architecture.png)

---

# Tech Stack

| Technology | Purpose |
|---|---|
| PySpark | Distributed Data Processing |
| Databricks | Lakehouse Platform |
| Delta Lake | Storage Format |
| Unity Catalog | Table Management |
| Spark SQL | Analytics Queries |
| Python | Programming Language |
| GitHub | Version Control |

---

# Project Architecture

The project follows the Medallion Architecture approach:

## Bronze Layer
Raw ingestion layer containing unprocessed source datasets.

Tables:
- customers
- orders
- products

Features:
- Raw data ingestion
- Managed Delta tables
- Unity Catalog integration

---

## Silver Layer
Cleaned and transformed business-ready data layer.

Transformations Performed:
- Duplicate removal
- Null handling
- Type casting
- Data validation
- Derived columns
- Joins

Output Table:
- sales_clean

---

## Gold Layer
Business analytics and KPI layer.

KPIs Generated:
- Monthly Sales
- Top Customers
- Category Revenue
- State-wise Analytics

Advanced Features:
- Window Functions
- Ranking
- Partitioning
- Spark SQL analytics

---

# Dataset Information

The project uses retail sales datasets:

## customers.csv
Contains customer details:
- customer_id
- customer_name
- city
- state
- signup_date

## orders.csv
Contains sales transaction details:
- order_id
- customer_id
- product_id
- quantity
- sales
- order_date
- payment_method

## products.csv
Contains product information:
- product_id
- product_name
- category
- price

---

# Data Pipeline Flow

```text
CSV Files
   ↓
Unity Catalog Tables
   ↓
Bronze Layer
   ↓
Silver Transformations
   ↓
Gold KPI Tables
   ↓
Analytics & Reporting
```

---

# PySpark Transformations

The project performs multiple PySpark transformations including:

## Data Cleaning
- Removing duplicates
- Handling null values
- Type conversions
- Data quality checks

## Joins
- Orders + Customers
- Orders + Products

## Aggregations
- Monthly revenue
- Customer revenue
- Category sales

## Window Functions
- Customer ranking by state
- Revenue ranking

## Partitioning
Data partitioned by:
- year
- month

---

# Performance Optimization

Implemented Spark optimization techniques:

- DataFrame caching
- Repartitioning
- Partition-based storage
- Spark execution plan analysis

---

# Delta Lake Features

The project uses Delta Lake tables to support:
- ACID transactions
- Scalable analytics
- Reliable storage
- Lakehouse architecture

---

# Unity Catalog Usage

Used Unity Catalog managed tables for:
- Centralized metadata management
- Modern Databricks architecture
- Table governance

---

# Project Structure

```text
spark-lakehouse-analytics-platform/
│
├── notebooks/
│   ├── 01_bronze_ingestion.py
│   ├── 02_silver_transformation.py
│   ├── 03_gold_kpis.py
│
├── screenshots/
│
├── datasets/
│
├── architecture.png
│
├── README.md
│
└── requirements.txt
```

---

# Sample KPIs Generated

## Monthly Sales
Tracks monthly revenue trends.

## Top Customers
Identifies highest revenue-generating customers.

## Category Revenue
Analyzes revenue by product category.

## State-wise Analytics
Provides geographical sales insights.

---

# Key Data Engineering Concepts Demonstrated

- Medallion Architecture
- Distributed Data Processing
- Data Cleaning
- Data Validation
- Delta Tables
- Partitioning
- Window Functions
- Spark SQL
- Big Data Analytics
- Lakehouse Architecture

---

# Screenshots

## Bronze Layer
(Add screenshot here)

## Silver Layer
(Add screenshot here)

## Gold KPI Outputs
(Add screenshot here)

## Window Function Results
(Add screenshot here)

---

# Future Improvements

Possible future enhancements:
- Airflow orchestration
- Real-time streaming ingestion
- CDC automation
- Dashboard integration
- Cloud deployment
- Automated scheduling

---

# Learning Outcomes

This project helped in understanding:
- PySpark DataFrames
- Spark transformations
- Distributed processing
- Lakehouse architecture
- Data Engineering workflows
- Analytics pipeline development

---


