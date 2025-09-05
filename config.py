from dotenv import load_dotenv
import os

load_dotenv()

PORT = os.getenv("PORT")
NAME = os.getenv("NAME")
HOST = os.getenv("HOST")
PASSWORD = os.getenv("PASSWORD")
USER = os.getenv("USER")