import os
from dotenv import load_dotenv

load_dotenv()


MONGO_URL = os.getenv("MONGO_URL")
DB_NAME = os.getenv("DB_NAME")
JWT_SECRET = os.getenv("JWT_SECRET")
JWT_EXP_SECONDS = int(os.getenv("JWT_EXP_SECONDS",3600))

