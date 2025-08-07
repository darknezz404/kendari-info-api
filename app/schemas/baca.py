from pydantic import BaseModel

class Data(BaseModel):
    title: str
    date: str
    category: str
    writer: str
    image: str
    views: str
    content: str

class News(BaseModel):
    status: int
    author: str
    data: Data