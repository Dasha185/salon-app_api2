from pydantic import BaseModel

class Master(BaseModel):
    name: str
    specialty: str
    rating: float

class AppointmentCreate(BaseModel):
    name: str
    service: str
    price: int
    master: Master
    confirmed: bool = False
    tags: list[str] = []
    notes: str | None = None

class AppointmentUpdate(BaseModel):
    name: str | None = None
    service: str | None = None
    price: int | None = None
    master: Master | None = None
    confirmed: bool | None = None
    tags: list[str] | None = None
    notes: str | None = None