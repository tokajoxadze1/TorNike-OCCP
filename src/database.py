from pymongo import MongoClient
from datetime import datetime
from . import config

client = MongoClient(config.MONGO_URI)
db = client[config.DB_NAME]
messages_collection = db["ocpp_messages"]

def store_message(charge_point_id, message_type, action, payload):
    messages_collection.insert_one({
        "charge_point_id": charge_point_id,
        "type": message_type,
        "action": action,
        "payload": payload,
        "timestamp": datetime.utcnow()
    })

def get_messages(limit=100):
    return list(messages_collection.find().sort("timestamp", -1).limit(limit))
