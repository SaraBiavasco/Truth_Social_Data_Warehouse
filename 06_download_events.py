#assignment 6

import json
import os
from pathlib import Path
import pyodbc

conn = pyodbc.connect(
    "DRIVER={ODBC Driver 18 for SQL Server};"
    f"SERVER={os.environ['LDS_SERVER']};"
    "DATABASE=ProjectAdditionalData2627;"
    f"UID={os.environ['LDS_USER']};"
    f"PWD={os.environ['LDS_PASSWORD']};"
    "TrustServerCertificate=yes;"
)

cursor = conn.cursor()

# qui si può cambiare la query per scaricare; abbiamo messo 6%, può essere qualunque numero 5<x=<100
cursor.execute("SELECT TOP 6 PERCENT * FROM events")

columns = [col[0] for col in cursor.description]
data = [dict(zip(columns, row)) for row in cursor.fetchall()]

with open(Path(__file__).resolve().parent.parent / "data" / "raw" / "events_sample.json", "w", encoding="utf-8") as f:
    json.dump(data, f, default=str)

conn.close()