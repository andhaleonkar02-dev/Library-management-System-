from pymongo import MongoClient
client = MongoClient("mongodb://localhost:27017/")
db = client["LibraryDB"]
books = db["books"]
print("Connected to MongoDB Successfully!")