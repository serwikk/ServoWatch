from dotenv import load_dotenv
import os

load_dotenv()

BROKER = os.getenv("BROKER")
PORT = os.getenv("PORT")
TOPIC = os.getenv("TOPIC")

