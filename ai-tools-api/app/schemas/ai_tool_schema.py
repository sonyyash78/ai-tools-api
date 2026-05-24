from pydantic import BaseModel


class AIToolBase(BaseModel):

    name: str

    category: str

    website: str

    pricing: str

    description: str


class AIToolCreate(AIToolBase):
    pass


class AIToolResponse(AIToolBase):

    id: int

    class Config:
        orm_mode = True