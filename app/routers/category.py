from fastapi import APIRouter, status, HTTPException, Query
from app.schemas.category import *
from bs4 import BeautifulSoup
from dotenv import load_dotenv
import requests
import os

load_dotenv()
router = APIRouter()

category_url = {
    'Crime': 'kriminal-sultra', 
    'Bisnis': 'bisnis-sultra',
    'Education': 'pendidikan-sultra',
    'Sports': 'olahraga-sultra',
    'Entertainment': 'entertainment-sultra',
    'Pemerintah': 'pemerintah-sultra',
    'Travel': 'wisata-sultra', 
    'Food': 'kuliner-sultra',
    'Teknologi': 'teknologi',
    'Event': 'event-sultra',
    'Politik': 'politik-sultra',
    'Opini': 'opini-sultra',
    'Loker': 'lowongan-kerja-sultra'
}

@router.get('/news/category/{category}', response_model=Category)
def search_news_by_category(category: Choice):
    berita = []
    try:
        res = requests.get(f'https://kendariinfo.com/berita/{category_url[category]}/')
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
        return Category(status=status.HTTP_200_OK, author=os.getenv('AUTHOR_NAME'), data=berita)
    except:
        raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail="Layanan tidak tersedia. Coba lagi nanti.")