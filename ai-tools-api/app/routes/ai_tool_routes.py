from fastapi import APIRouter, Depends

from sqlalchemy.orm import Session

from app.database.db import SessionLocal

from app.schemas.ai_tool_schema import (
    AIToolCreate,
    AIToolResponse
)

from app.services.ai_tool_service import (
    get_all_tools,
    create_tool
)

router = APIRouter()


def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()


@router.get("/all-ai", response_model=list[AIToolResponse])
def all_ai_tools(
    db: Session = Depends(get_db)
):

    return get_all_tools(db)


@router.post("/create-ai", response_model=AIToolResponse)
def add_ai_tool(
    tool: AIToolCreate,
    db: Session = Depends(get_db)
):

    return create_tool(db, tool)