from fastapi import FastAPI

from app.database.db import engine, Base

from app.routes.ai_tool_routes import router

from app.models.ai_tool_model import AITool

from insert_data import tools 

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="AI Tools API"
)

app.include_router(router)