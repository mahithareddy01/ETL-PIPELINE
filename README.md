# 🛠 ETL Pipeline for Telco Customer Churn Analysis

## 🔹 Overview
This project implements an end-to-end ETL (Extract, Transform, Load) pipeline for Telco Customer Churn data. It extracts raw data, cleans and transforms it, loads it into a Supabase database, validates the data, and performs analysis with metrics and visualizations.

---

## 📚 Pipeline Components

### 1. **Extract**
- `extract.py`  
- Reads raw CSV from `data/raw/` folder.
- Validates file existence.

### 2. **Transform**
- `transform.py`  
- Cleans and transforms the dataset:
  - Handles numeric conversions and missing values
  - Creates new features: `tenure_group`, `monthly_charge_segment`, `has_internet_service`, `is_multi_line_user`, `contract_type_code`
  - Drops unnecessary columns
- Saves cleaned CSV to `data/staged/telco_cleaned.csv`.

### 3. **Load**
- `load.py`  
- Connects to Supabase using credentials from `.env`.
- Creates table `customer_churn` (if not exists)
- Loads staged CSV in batches.
- Handles JSON compliance for NaNs and infinities.

### 4. **Validate**
- `validate.py`  
- Checks missing values and basic integrity of the staged CSV.
- Prints validation summary.

### 5. **Analysis**
- `etl_analysis.py`  
- Reads data from Supabase and generates metrics:
  - Churn percentage
  - Average monthly charges per contract
  - Count of customers per `tenure_group`
  - Internet service distribution
  - Pivot table: Churn vs Tenure Group
- Optional visualizations:
  - Churn rate by Monthly Charge Segment
  - Histogram of TotalCharges
  - Bar plot of Contract types
- Saves summary CSV to `data/processed/analysis_summary.csv`.

---

## 💻 How to Run

1. **Install dependencies**:

```bash
pip install -r requirements.txt
```

2. **Set up environment:**
Create `.env` with Supabase keys:
```bash
SUPABASE_URL=<your_url>
SUPABASE_KEY=<your_key>
```
3. **Run the ETL pipeline:**
```bash
python SCRIPT/extract.py
python SCRIPT/transform.py
python SCRIPT/load.py
python SCRIPT/validate.py
python SCRIPT/etl_analysis.py
```
4. **Check outputs:**
- Cleaned CSV: `data/staged/telco_cleaned.csv`

- Analysis summary: `data/processed/analysis_summary.csv`
