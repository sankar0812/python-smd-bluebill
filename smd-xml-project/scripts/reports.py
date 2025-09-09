import pandas as pd
import os
from pymongo import MongoClient
import yaml
from pandas import json_normalize

# Load config
with open("config/config.yaml") as f:
    config = yaml.safe_load(f)

mongo_cfg = config["mongodb"]
report_folder = config["report_folder"]
os.makedirs(report_folder, exist_ok=True)

client = MongoClient(host=mongo_cfg["host"])
db = client[mongo_cfg["db"]]
collection = db[mongo_cfg["collection"]]

def generate_report():
    """Generate a dynamic report by flattening MongoDB documents"""
    documents = list(collection.find())
    if not documents:
        return None

    # Flatten nested structures dynamically
    df = json_normalize(documents)
    
    file_path = os.path.join(report_folder, "dynamic_report.xlsx")
    df.to_excel(file_path, index=False)
    return file_path
