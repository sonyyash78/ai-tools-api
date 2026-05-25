from fastapi import HTTPException

from sqlalchemy.orm import Session

from app.models.ai_tool_model import AITool


# GET ALL AI TOOLS
def get_all_tools(db: Session):

    return db.query(AITool).all()


# CREATE AI TOOL
def create_tool(db: Session, tool_data):

    # CHECK DUPLICATE
    exists = db.query(AITool).filter(
        AITool.name == tool_data.name
    ).first()

    # IF TOOL ALREADY EXISTS
    if exists:

        raise HTTPException(
            status_code=400,
            detail="Tool already exists 😄"
        )

    # NEW TOOL OBJECT
    tool = AITool(

        name=tool_data.name,

        category=tool_data.category,

        website=tool_data.website,

        pricing=tool_data.pricing,

        description=tool_data.description
    )

    # ADD TO DATABASE
    db.add(tool)

    # SAVE CHANGES
    db.commit()

    # REFRESH OBJECT
    db.refresh(tool)

    # RETURN CREATED TOOL
    return tool
