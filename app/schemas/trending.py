from pydantic import BaseModel
from typing import List

class News(BaseModel):
    url: str
    title: str
    author_name: str
    time: str
    
class Trending(BaseModel):
    status: int
    author: str
    data: List[News]