import os
from pymongo import MongoClient

# MongoDB connection - reads from MONGODB_URI env variable, defaults to localhost
MONGODB_URI = os.environ.get("MONGODB_URI", "mongodb://localhost:27017/")
client = MongoClient(MONGODB_URI)

def get_db_collection(database, table):
    db = client[database]
    collection = db[table]
    return collection