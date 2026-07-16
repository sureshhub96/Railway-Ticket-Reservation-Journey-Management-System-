from fastapi import FastAPI

from app.database import Base, engine

# Import Models
from app.models.user import User
from app.models.train import Train
from app.models.booking import Booking
from app.models.journey import Journey

# Import Routers
from app.routes.auth import router as auth_router
from app.routes.train import router as train_router
from app.routes.booking import router as booking_router
from app.routes.journey import router as journey_router
from app.routes.report import router as report_router

# Create Database Tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Railway Ticket Reservation System API",
    description="FastAPI project for Railway Ticket Reservation with JWT Authentication",
    version="1.0.0"
)

# Root Endpoint
@app.get("/", tags=["Home"])
def home():
    return {
        "message": "Welcome to Railway Ticket Reservation System API",
        "version": "1.0.0",
        "docs": "/docs",
        "redoc": "/redoc"
    }

# Include Routers
app.include_router(auth_router)
app.include_router(train_router)
app.include_router(booking_router)
app.include_router(journey_router)
app.include_router(report_router)