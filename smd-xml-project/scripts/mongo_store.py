from pymongo import MongoClient
import yaml

# Load config
with open("config/config.yaml") as f:
    config = yaml.safe_load(f)

mongo_cfg = config["mongodb"]
client = MongoClient(host=mongo_cfg["host"])
db = client[mongo_cfg["db"]]
collection = db[mongo_cfg["collection"]]

def store_order(order):
    """Insert a single order dict into MongoDB"""
    collection.insert_one(order)

