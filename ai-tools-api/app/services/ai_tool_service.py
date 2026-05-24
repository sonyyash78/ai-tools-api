from sqlalchemy.orm import Session

from app.models.ai_tool_model import AITool


def get_all_tools(db: Session):

    return db.query(AITool).all()


def create_tool(db: Session, tool_data):

    tool = AITool(

        name=tool_data.name,

        category=tool_data.category,

        website=tool_data.website,

        pricing=tool_data.pricing,

        description=tool_data.description
    )

    db.add(tool)

    db.commit()

    db.refresh(tool)

    return tool