
import os 
from dotenv import load_dotenv

load_dotenv() # This loads the variables from .env
DATABASE_URL = os.getenv("DATABASE_URL")