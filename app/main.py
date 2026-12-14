from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.db.base import Base
from app.db.session import engine, SessionLocal
from app.services.plan import create_default_plans
from app.api.routers import plans, clients, memberships, visits
from app import models


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)

    with SessionLocal() as db:
        create_default_plans(db)

    yield

    engine.dispose()


app = FastAPI(
    title="Pulsea Fitness API",
    description="API для управления абонементами фитнес-клуба",
    version="1.0.0",
    lifespan=lifespan,
)

app.include_router(plans.router)
app.include_router(clients.router)
app.include_router(memberships.router)
app.include_router(visits.router)


@app.get("/")
def root():
    return {"message": "Pulsea API is running"}
