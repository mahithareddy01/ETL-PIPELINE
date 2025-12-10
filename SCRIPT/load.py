import os
import pandas as pd
from supabase import create_client, Client
from dotenv import load_dotenv

# Initialize Supabase client
def get_supabase_client():
    load_dotenv()
    url = os.getenv("SUPABASE_URL")
    key = os.getenv("SUPABASE_KEY")
    if not url or not key:
        raise ValueError("❌ Missing SUPABASE_URL or SUPABASE_KEY in .env")
    return create_client(url, key)

# ------------------------------------------------------
# Step 1: Create table if not exists
# ------------------------------------------------------
def create_table_if_not_exists():
    try:
        supabase = get_supabase_client()
        create_table_sql = """
        CREATE TABLE customer_churn (
            id BIGSERIAL PRIMARY KEY,
            tenure INTEGER,
            MonthlyCharges FLOAT,
            TotalCharges FLOAT,
            Churn TEXT,
            InternetService TEXT,
            Contract TEXT,
            PaymentMethod TEXT,
            tenure_group TEXT,
            monthly_charge_segment TEXT,
            has_internet_service INTEGER,
            is_multi_line_user INTEGER,
            contract_type_code INTEGER
        );
        """
        try:
            supabase.rpc('execute_sql', {'query': create_table_sql}).execute()
            print("✅ Table 'customer_churn' created or already exists")
        except Exception as e:
            print(f"ℹ️  Note: {e}")
            print("ℹ️  Table will be created on first insert")
    except Exception as e:
        print(f"⚠️  Error checking/creating table: {e}")
        print("ℹ️  Trying to continue with data insertion...")

# ------------------------------------------------------
# Step 2: Load CSV data into Supabase table
# ------------------------------------------------------
def load_to_supabase(staged_path: str, table_name: str = "customer_churn"):
    if not os.path.isabs(staged_path):
        staged_path = os.path.abspath(os.path.join(os.path.dirname(__file__), staged_path))

    if not os.path.exists(staged_path):
        print(f"❌ Error: File not found at {staged_path}")
        return

    supabase = get_supabase_client()
    df = pd.read_csv(staged_path)
    total_rows = len(df)
    batch_size = 200

    print(f"📊 Loading {total_rows} rows into '{table_name}'...")

    for i in range(0, total_rows, batch_size):
        batch = df.iloc[i:i + batch_size].copy()

        # Make batch JSON-compliant
        batch = batch.replace({float('nan'): None, pd.NA: None, float('inf'): None, -float('inf'): None})
        batch = batch.applymap(lambda x: None if pd.isna(x) else x)

        records = batch.to_dict('records')

        try:
            response = supabase.table(table_name).insert(records).execute()
            if hasattr(response, 'error') and response.error:
                print(f"⚠️  Error in batch {i//batch_size + 1}: {response.error}")
            else:
                end = min(i + batch_size, total_rows)
                print(f"✅ Inserted rows {i+1}-{end} of {total_rows}")
        except Exception as e:
            print(f"⚠️  Error in batch {i//batch_size + 1}: {str(e)}")
            continue

    print(f"🎯 Finished loading data into '{table_name}'.")

# ------------------------------------------------------
# Step 3: Run as standalone script
# ------------------------------------------------------
if __name__ == "__main__":
    staged_csv_path = os.path.join("..", "data", "staged", "telco_cleaned.csv")
    create_table_if_not_exists()
    load_to_supabase(staged_csv_path)