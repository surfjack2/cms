from pydantic import BaseModel

class EntityCreate(BaseModel):
    name: str
    description: str

class EntityResponse(BaseModel):
    id: int
    name: str
    description: str

    class Config:
        orm_mode = True
