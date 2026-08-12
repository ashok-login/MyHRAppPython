from dotenv import load_dotenv
import os

load_dotenv()

CLIENT_ID = os.environ["CLIENT_ID"]
CLIENT_SECRET = os.environ["CLIENT_SECRET"]
AUTHORITY = os.environ["AUTHORITY"]
REDIRECT_PATH = os.environ["REDIRECT_PATH"]

SESSION_TYPE = "filesystem"