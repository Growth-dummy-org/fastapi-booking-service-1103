from fastapi import FastAPI

from . import store
from .models import Booking

# build variant 2
app = FastAPI(title="Booking service", version="0.1.2")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/bookings")
def search(name: str = ""):
    return store.find_by_name(name)


@app.post("/bookings")
def create(item: Booking):
    store.add(item.name)
    return item
