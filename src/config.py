import os
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

DATA_PATH = "data"
DB_PATH = "db"

CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200

TOP_K = 3