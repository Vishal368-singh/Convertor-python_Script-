import pandas as pd
import uuid
import json
from datetime import datetime

# ===== CONFIG =====
INPUT_FILE = "Your_Excel_File_Name.xlsx"      # Your Excel file
OUTPUT_FILE = "Output_JSON_Format.json"  # Output JSON file
SHEET_NAME = "Sheet1"                     

# Load Excel
df = pd.read_excel(INPUT_FILE, sheet_name=SHEET_NAME)

# Group tasks by project (since multiple tasks belong to the same project)
grouped = df.groupby(["Project", "Client", "Category", "Lead"])["Tasks"].apply(list).reset_index()

records = []
now_timestamp = int(datetime.now().timestamp() * 1000)  # current timestamp in ms

for _, row in grouped.iterrows():
    # Simulate MongoDB ObjectId with a 24-char hex string
    oid = uuid.uuid4().hex[:24]

    record = {

        #Put the column names which to map into json cols
        "_id": {"$oid": oid},
        "projectName": row["Project"],
        "client": row["Client"],
        "projectLead": row["Lead"],
        "category": row["Category"],
        "modules": row["Tasks"],
        "createdAt": {"$date": {"$numberLong": str(now_timestamp)}},
        "updatedAt": {"$date": {"$numberLong": str(now_timestamp)}},
        "__v": {"$numberInt": "0"},
        
    }
    records.append(record)

# Save as JSON
with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    json.dump(records, f, indent=2, ensure_ascii=False)

print(f"JSON file created: {OUTPUT_FILE}")

