from motor.motor_asyncio import AsyncIOMotorClientEncryption 
from config import MONGO_URL,DB_NAME

client = AsyncIOMotorClientEncryption(MONGO_URL)

database = client[DB_NAME]