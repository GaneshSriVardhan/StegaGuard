from pymongo import MongoClient
import os
from dotenv import load_dotenv

load_dotenv()

MONGO_URI = os.getenv("MONGO_URI")

client = MongoClient(MONGO_URI)

db = client["StegaGuard"]

users_collection = db["users"]
friends_collection = db["friends"]
notifications_collection=db["notifications"]
secret_collection = db["secrets"]
messages_collection = db["messages"]
