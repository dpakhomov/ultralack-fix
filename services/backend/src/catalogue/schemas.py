from pydantic import BaseModel, Field


class Category(BaseModel):
    id: int
    name: str
    short_name: str
    desc: str
    long_desc: str
