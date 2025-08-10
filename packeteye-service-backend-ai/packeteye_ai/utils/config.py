import os
from dotenv import load_dotenv

pwd_root = os.path.dirname(os.path.abspath(os.path.dirname(os.path.abspath(os.path.dirname(__file__)))))
load_dotenv(os.path.join(pwd_root, ".env"))

DEBUG = None if os.getenv("DEBUG") == None else bool(os.getenv("DEBUG"))

SERVER_HOST = os.getenv("SERVER_HOST")
SERVER_PORT = None if os.getenv("SERVER_PORT") == None else int(os.getenv("SERVER_PORT"))

REDIS_HOST = os.getenv("REDIS_HOST")
REDIS_PORT = None if os.getenv("REDIS_PORT") == None else int(os.getenv("REDIS_PORT"))
REDIS_USERNAME = os.getenv("REDIS_USERNAME")
REDIS_PASSWORD = os.getenv("REDIS_PASSWORD")