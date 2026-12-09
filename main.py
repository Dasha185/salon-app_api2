from fastapi import FastAPI, HTTPException, Query
from pathlib import Path
import json

app = FastAPI()


BASE_DIR = Path(__file__).resolve().parent
APPOINTMENTS_FILE = BASE_DIR/"Nosikova.json"

def load_data():
    with APPOINTMENTS_FILE.open("r", encoding="utf-8") as file:
        return json.load(file)

@app.get("/")
def home():
    return {"message": "Сервер работает"}

@app.get("/appointments")
def get_appointments():
    return load_data()

@app.get("/appointments/search")
def search_appointments(q: str):
    appointments = load_data()
    result = []
    for appointment in appointments:
        if q.lower() in appointment["name"].lower():
            result.append(appointment)
    return result

@app.get("/appointments/{id}")
def get_appointmentsID(id: int):
    appointments = load_data()

    for appointment in appointments:
        if appointment["id"] == id:
            return appointment

    raise HTTPException(
        status_code=404,
        detail="Запись не найдена"
    )