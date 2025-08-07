from pydantic import BaseModel
from typing import List

class News(BaseModel):
    url: str
    title: str
    author_name: str
    date: str

class SearchResponse(BaseModel):
    status: int
    author: str
    data: List[News]
