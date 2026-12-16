import os

from pymongo import MongoClient

client = MongoClient(
    os.getenv("MONGO_URI", "mongodb://localhost:27017"),
    serverSelectionTimeoutMS=3000,
)
db = client["contractiq"]
contracts = db["contracts"]
