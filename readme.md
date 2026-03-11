# Public Data Integration & Analytics Pipeline

A Python-based ETL (Extract, Transform, Load) pipeline designed to ingest, clean, and standardize public agricultural datasets from Statistics Canada (StatCan).

## 🎯 Project Overview
Agricultural research often involves "messy" public data with inconsistent units, revision markers, and complex headers. This project automates the cleaning of **StatCan Table 32-10-0359-01** (Principal Field Crops), transforming it from a human-readable report into a **research-ready, Tidy Data format**.

## 🛠️ Tech Stack
- **Language:** Python 3.10+
- **Libraries:** Pandas (ETL), Matplotlib/Seaborn (Visualization)
- **Data Architecture:** Designed for Microsoft Fabric / Power BI integration
- **Standards:** JSON-based Metadata Schema (Data Governance)

## 🚀 Key Features & Logic
- **Dynamic Header Detection:** Automatically searches for starting data points to handle inconsistent government CSV formatting.
- **Data Normalization:** - Stripped string-based revision markers (e.g., 'r' flags) to allow for numerical analysis.
    - Standardized crop names by removing footnote references via Regex.
- **Reshaping (Wide-to-Long):** Pivoted multi-year columns into a single time-series dimension, optimized for SQL and Power BI.
- **Error Handling:** Implemented `try-except` blocks and file-path validation for production stability.

## 📊 Visualized Insights
![Output after Cleaning](Output.png)
![Crop Trends Dashboard](crop_trends_dashboard.png)
*Initial exploratory analysis generated via Seaborn. The output is structured for seamless import into Power BI for reporting.*

## 📂 Project Structure
- `pipeline.py`: The core ETL script including cleaning and visualization logic.
- `schema.json`: Data dictionary and lineage documentation (Data Governance).
- `requirements.txt`: Python dependencies.
- `/raw data`: Original dataset from Statistics Canada.
- `cleaned_agri_data.csv`: The final standardized output.

## ⚙️ Setup & Usage
1. Clone the repository.
2. Install dependencies:
   ```pip install -r requirements.txt```