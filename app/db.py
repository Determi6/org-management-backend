from pymongo import MongoClient
import os
from dotenv import load_dotenv
load_dotenv()

client = MongoClient(os.getenv("MONGODB_URI","mongodb://localhost:27017"))
master_db = client["master_db"]
