from pydantic import BaseModel
from enum import Enum
from typing import List

class Choice(str, Enum):
    crime = 'Crime'
    bisnis = 'Bisnis'
    education = 'Education'
    sports = 'Sports'
    entertainment = 'Entertainment'
    pemerintah = 'Pemerintah'
    travel = 'Travel'
    food = 'Food'
    teknologi = 'Teknologi'
    event = 'Event'
    politik = 'Politik'
    opini = 'Opini'
    loker = 'Loker'

class News(BaseModel):
    url: str
    title: str
    author_name: str
    time: str

class Category(BaseModel):
    status: int
    author: str
    data: List[News]