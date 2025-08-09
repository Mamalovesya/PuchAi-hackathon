from fastapi import FastAPI
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

app = FastAPI()

# Access environment variables
AUTH_TOKEN = os.getenv("AUTH_TOKEN")
MY_NUMBER = os.getenv("MY_NUMBER")

@app.get("/")
def read_root():
    return {
        "message": "FastAPI is running 🚀",
        "auth_token": AUTH_TOKEN,
        "my_number": MY_NUMBER
    }

@app.get("/hello/{name}")
def say_hello(name: str):
    return {"message": f"Hello, {name}!"}
