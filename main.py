import os
from fastapi import FastAPI
from fastapi import Query
from fastapi.middleware.cors import CORSMiddleware
from supabase import create_client, Client
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

url: str = os.getenv("SUPABASE_URL")
key: str = os.getenv("SUPABASE_KEY")
supabase: Client = create_client(url, key)

@app.get("/")
def hello():
    return { "message": "Hello World"}

@app.get("/items")
def get_items():
    response = supabase.table("items").select("*").execute()
    return response.data

@app.post("/items")
def create_item(name: str = Query(...), place: str = Query(...)):
    response = supabase.table("items").insert({"name": name, "place": place}).execute()
    return response.data