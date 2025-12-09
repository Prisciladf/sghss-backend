from fastapi import FastAPI
from app.api import patients, auth, appointments
from app.db import Base, engine

# cria tabelas (somente dev)
Base.metadata.create_all(bind=engine)

app = FastAPI(title="SGHSS - API")

app.include_router(auth.router)
app.include_router(patients.router)
app.include_router(appointments.router)

@app.get("/")
def health():
    return {"status": "ok"}
