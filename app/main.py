from fastapi import FastAPI
from app.routes import users
from app.database import Base, engine

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="User Management Service")

# Include routes
app.include_router(users.router)
