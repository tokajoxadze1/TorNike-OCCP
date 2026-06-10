import os

MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017/")
DB_NAME = os.getenv("DB_NAME", "ocpp_csms")
PORT = int(os.getenv("PORT", "8080"))
