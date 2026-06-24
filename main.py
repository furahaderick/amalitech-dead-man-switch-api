from fastapi import FastAPI

from app.core.config import settings
from app.core.database import Base, engine
from app.routes import monitors

Base.metadata.create_all(bind=engine)

app = FastAPI(title=settings.APP_NAME, summary=settings.APP_SUMMARY)


@app.get("/health", tags=["API Health Check"])
def get_health_status():
    return {"Status": "Ok"}


app.include_router(monitors.router)
