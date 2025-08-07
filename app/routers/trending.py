from fastapi import APIRouter, status, HTTPException, Query
from app.schemas.trending import *
from bs4 import BeautifulSoup
from dotenv import load_dotenv
import requests
import os

load_dotenv()
router = APIRouter()

@router.get('/news/trending', response_model=Trending)
def trending_news():
    berita = []
    try:
        res = requests.get('https://kendariinfo.com/trending/')
        html = res.text
        soup = BeautifulSoup(html, 'html.parser')

        all_news = soup.select('article.ArchivePost')
        for news in all_news:
            link = news.find('a', class_='titlePostlink')
            author = news.find('a', rel='author')
            time_class = news.find('time', class_='timeago') if news.find('time', class_='timeago') else news.find('time', class_='dateTime')
            if link and link.has_attr('href'):
                url = link['href']
                title = link.get_text(strip=True)
            else: 
                continue
            
            if author:
                author_name = author.get_text(strip=True)
            else:
                author = 'Not Found'

            if time_class:
                time = time_class.get_text(strip=True)
            else:
                time = 'Not Found'

            berita.append(News(url=url, title=title, author_name=author_name, time=time))
        return Trending(status=status.HTTP_200_OK, author=os.getenv('AUTHOR_NAME'), data=berita)
    except:
        raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail="Layanan tidak tersedia. Coba lagi nanti.")