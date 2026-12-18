from fastapi import FastAPI, HTTPException
from pathlib import Path
import json
from fastapi import FastAPI, HTTPException, Response, status
from models import Master, AppointmentCreate, AppointmentUpdate

app = FastAPI()


BASE_DIR = Path(__file__).resolve().parent
APPOINTMENTS_FILE = BASE_DIR/"Nosikova.json"

def load_data():
    with APPOINTMENTS_FILE.open("r", encoding="utf-8") as file:
        return json.load(file)
    
def save_data(appointments):
    with APPOINTMENTS_FILE.open("w", encoding="utf-8") as file:
        json.dump(
            appointments,
            file,
            ensure_ascii=False,
            indent=4
        )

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
    
@app.post("/appointments", status_code=status.HTTP_201_CREATED)
def create_appointment(appointment: AppointmentCreate):
    appointments = load_data()
    new_id = max(
        (item["id"] for item in appointments),
        default=0
    ) + 1
    new_appointment = {
        "id": new_id,
        **appointment.model_dump()
    }
    appointments.append(new_appointment)
    save_data(appointments)
    return new_appointment

@app.put("/appointments/{id}")
def replace_appointment(id: int, appointment: AppointmentCreate):
    appointments = load_data()
    for index, item in enumerate(appointments):
        if item["id"] == id:
            new_appointment = {
                "id": id,
                **appointment.model_dump()
            }
            appointments[index] = new_appointment
            save_data(appointments)
            return new_appointment
    raise HTTPException(
        status_code=404,
        detail="Запись не найдена"
    )
    
@app.patch("/appointments/{id}")
def update_appointment(id: int, appointment: AppointmentUpdate):
    appointments = load_data()
    update_data = appointment.model_dump(exclude_unset=True)
    for index, item in enumerate(appointments):
        if item["id"] == id:
            updated_item = {**item, **update_data}
            appointments[index] = updated_item
            save_data(appointments)
            return updated_item
    raise HTTPException(
        status_code=404,
        detail="Запись не найдена"
    )
    
@app.delete("/appointments/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_appointment(id: int):
    appointments = load_data()
    for index, item in enumerate(appointments):
        if item["id"] == id:
            appointments.pop(index)
            save_data(appointments)
            return Response(status_code=status.HTTP_204_NO_CONTENT)
    raise HTTPException(
        status_code=404,
        detail="Запись не найдена"
    )