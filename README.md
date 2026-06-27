# 📊 Sales ETL Dashboard

## Overview

Sales ETL Dashboard is an end-to-end data analytics project that demonstrates the complete lifecycle of data processing:

* Data generation
* ETL pipeline development
* Data storage in PostgreSQL
* Data analysis with SQL
* Interactive dashboard creation in Power BI

The project simulates a real-world sales environment by generating 50,000 sales records and processing them through a fully automated ETL workflow.

---

## Architecture

```text
Sales Data (CSV)
        ↓
   Extract (Python)
        ↓
 Transform (Pandas)
        ↓
  Load (PostgreSQL)
        ↓
   Power BI Dashboard
```

---

## Technologies Used

| Technology   | Purpose                 |
| ------------ | ----------------------- |
| Python       | ETL development         |
| Pandas       | Data transformation     |
| PostgreSQL   | Data storage            |
| SQLAlchemy   | Database connection     |
| SQL          | Data analysis           |
| Power BI     | Dashboard visualization |
| Git & GitHub | Version control         |

---

## Project Structure

```text
sales-etl-dashboard/

├── generate_data.py
├── extract.py
├── transform.py
├── load.py
├── main.py
├── test_connection.py
├── requirements.txt
│
│
└── README.md
```

---

## ETL Process

### 1. Extract

The ETL pipeline extracts sales data from a CSV file generated with realistic business information.

### 2. Transform

Data transformations include:

* Removing duplicate records
* Converting date fields
* Calculating total sales amount
* Data quality validation

### 3. Load

Processed data is loaded into PostgreSQL using SQLAlchemy.

---

## Dataset

The dataset contains approximately:

* 50,000 sales transactions
* Multiple products
* Multiple cities
* Transaction dates
* Quantities sold
* Unit prices
* Calculated sales values

Example:

| Date       | Product | Quantity | Unit Price | City   |
| ---------- | ------- | -------- | ---------- | ------ |
| 2026-01-10 | Laptop  | 2        | 1200       | Panama |
| 2026-01-11 | Mouse   | 5        | 20         | Colon  |

---

## Database

Database: `ventas_db`

Main table:

```sql
ventas
```

Example query:

```sql
SELECT
    producto,
    SUM(venta_total) AS ventas_totales
FROM ventas
GROUP BY producto
ORDER BY ventas_totales DESC;
```

## How to Run

### Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/sales-etl-dashboard.git

cd sales-etl-dashboard
```

### Create virtual environment

```bash
python -m venv venv
```

### Activate environment

Windows:

```bash
venv\Scripts\activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Run ETL

```bash
python main.py
```

---

## Results

* 50,000+ records processed
* PostgreSQL integration
* Automated ETL workflow
* Interactive Power BI dashboard
* SQL-based analytical reporting

---

## Skills Demonstrated

* Data Cleaning
* Data Transformation
* ETL Development
* SQL Querying
* Database Management
* Business Intelligence
* Data Visualization
* Python Programming
* PostgreSQL
* Power BI

---

## Future Improvements

* Automated scheduled ETL execution
* Docker deployment
* REST API integration
* Cloud database deployment
* Advanced Power BI analytics

---

## Author

Samuel

Data Analytics Portfolio Project
