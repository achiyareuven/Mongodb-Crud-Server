# import os
# import pymongo
# from  models.soldier import Soldier
# from typing import Any, Dict ,Optional
# from pymongo.errors import ServerSelectionTimeoutError


import os
import pymongo
from typing import Any, Dict, Optional
from pymongo.errors import ServerSelectionTimeoutError
from models.soldier import Soldier

class Dal:
    def __init__(self):
        self.host        = os.getenv("DB_HOST", "mongodb")
        self.port        = int(os.getenv("DB_PORT", "27017"))
        self.user        = os.getenv("MONGO_INITDB_ROOT_USERNAME", "")
        self.password    = os.getenv("MONGO_INITDB_ROOT_PASSWORD", "")
        self.database    = os.getenv("MONGO_INITDB_DATABASE", "enemy_soldiers")
        self.auth_source = os.getenv("DB_AUTH_SOURCE", "admin")

        # התחברות עם הזדהות (URI מפורש)
        uri = f"mongodb://{self.user}:{self.password}@{self.host}:{self.port}/{self.database}?authSource={self.auth_source}"
        self.client = pymongo.MongoClient(uri, serverSelectionTimeoutMS=5000)

        try:
            self.client.admin.command("ping")
        except ServerSelectionTimeoutError as e:
            raise RuntimeError(f"MongoDB unreachable at {self.host}:{self.port}: {e}")

        self.db = self.client[self.database]
        self.collection = self.db["soldier_details"]

    def find_all(self, collection_name: Optional[str] = None):
        col = self.db[collection_name] if collection_name else self.collection
        return list(col.find({}, {"_id": 0}))

    def insert_soldier(self, data: Dict[str, Any]) -> str:
        soldier = Soldier(
            first_name=data["first_name"],
            last_name=data["last_name"],
            phone_number=data["phone_number"],
            rank=data["rank"],
        )
        res = self.collection.insert_one(soldier.to_dict())
        return str(res.inserted_id)

    def update_data(self, id, update):
        return self.collection.update_one({"id": id}, {"$set": update}).modified_count

    def delete_data(self, id):
        return self.collection.delete_one({"id": id}).deleted_count



















#
# class Dal:
#     def __init__(self):
#         self.host = os.getenv("DB_HOST","mongodb")
#         self.user = os.getenv("MONGO_INITDB_ROOT_USERNAME","")
#         self.database = os.getenv("MONGO_INITDB_DATABASE","enemy_soldiers")
#         self.port = int(os.getenv("DB_PORT", "27017"))
#         self.auth_source = os.getenv("DB_AUTH_SOURCE", "admin")
#         self.password = os.getenv("MONGO_INITDB_ROOT_PASSWORD","")
#
#         client_kwargs: Dict[str, Any] = {
#             "host": self.host,
#             "port": self.port,
#             "serverSelectionTimeoutMS": 5000,
#         }
#         if self.user and self.password:
#             client_kwargs.update({
#                 "username": self.user,
#                 "password": self.password,
#                 "authSource": self.auth_source,
#             })
#         self.client = pymongo.MongoClient(**client_kwargs)
#
#
#         self.db = self.client[self.database]
#         self.collection = self.db["soldier_details"]
#
#         try:
#             self.client.admin.command("ping")
#         except ServerSelectionTimeoutError as e:
#             raise RuntimeError(f"MongoDB unreachable at {self.host}:{self.port}: {e}")
#
#     def find_all(self, collection_name: Optional[str] = None):
#         if collection_name:
#             col = self.db[collection_name]
#         else:
#             col = self.collection
#         return list(col.find({}, {"_id": 0}))
#
#     def insert_soldier(self, data: Dict[str, Any]) -> str:
#         soldier = Soldier(
#             first_name=data["first_name"],
#             last_name=data["last_name"],
#             phone_number=data["phone_number"],
#             rank=data["rank"]
#         )
#         res = self.collection.insert_one(soldier.to_dict())
#         return str(res.inserted_id)
#     def update_data(self,id,update):
#         return self.collection.update_one({"id":id},{"$set":update}).modified_count
#
#
#
#     def delete_data(self,id):
#         return self.collection.delete_one({"id":id}).deleted_count

