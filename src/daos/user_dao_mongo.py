"""
User DAO MongoDB (Data Access Object)
SPDX - License - Identifier: LGPL - 3.0 - or -later
"""
import os
from dotenv import load_dotenv
from pymongo import MongoClient
from models.user import User

class UserDAOMongo:
    def __init__(self):
        try:
            env_path = ".env"
            load_dotenv(dotenv_path=env_path)
            mongo_host = os.getenv("MONGODB_HOST")
            self.client = MongoClient(
                host=mongo_host,
                port=27017,
                username="labo01",
                password="labo01"
            )
            self.db = self.client["labo01_db"]
            self.collection = self.db["users"]
        except Exception as e:
            print("Erreur : " + str(e))

    def _get_next_id(self):
        """ Get next auto-incremented ID using a counters collection """
        counter = self.db["counters"].find_one_and_update(
            {"_id": "users"},
            {"$inc": {"seq": 1}},
            upsert=True,
            return_document=True
        )
        return counter["seq"]

    def select_all(self):
        """ Select all users from MongoDB """
        docs = self.collection.find()
        return [User(doc["id"], doc["name"], doc["email"]) for doc in docs]

    def insert(self, user):
        """ Insert given user into MongoDB """
        new_id = self._get_next_id()
        self.collection.insert_one({
            "id": new_id,
            "name": user.name,
            "email": user.email
        })
        return new_id

    def update(self, user):
        """ Update given user in MongoDB """
        self.collection.update_one(
            {"id": user.id},
            {"$set": {"name": user.name, "email": user.email}}
        )

    def delete(self, user_id):
        """ Delete user from MongoDB with given user ID """
        self.collection.delete_one({"id": user_id})

    def delete_all(self):
        """ Empty users collection in MongoDB """
        self.collection.delete_many({})
        self.db["counters"].delete_one({"_id": "users"})

    def close(self):
        self.client.close()
