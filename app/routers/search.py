from fastapi import APIRouter, status, HTTPException
from app.schemas.search import *
from bs4 import BeautifulSoup
from dotenv import load_dotenv
import requests
import os

load_dotenv()
router = APIRouter()

@router.get('/news/search', response_model=SearchResponse)
def look_for_news(q: str):
    berita = []
    try:
        res = requests.get(f'https://kendariinfo.com/?s={q}')
        html = res.text

        soup = BeautifulSoup(html, 'html.parser')

        article = soup.select('article.ArchivePost')
        for news in article:
            a = news.find('a', class_="titlePostlink")
            author = news.find('a', rel='author')
            time_class = news.find('time', class_='timeago') if news.find('time', class_='timeago') else news.find('time', class_='dateTime')
            if a and a.has_attr('href'):
                link = a['href']
                title = a.get_text(strip=True)
            else:
                continue

            if author:
                author_name = author.get_text(strip=True)
            else:
                author_name = 'Not Found'

            if time_class:
                datetime = time_class.get_text(strip=True)
            else:
                datetime = 'Not Found'

            berita.append(News(url=link, title=title, author_name=author_name, date=datetime))
        return SearchResponse(status=status.HTTP_200_OK, author=os.getenv('AUTHOR_NAME'), data=berita)
    except Exception as e:
        print(e)
        raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail='Layanan tidak tersedia. Coba lagi nanti')