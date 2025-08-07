from fastapi import APIRouter, status, HTTPException
from bs4 import BeautifulSoup
from pydantic import AnyUrl
from app.schemas.baca import *
from dotenv import load_dotenv
import requests
import os

def clean_paragraph(text: str) -> str:
    if 'Post Views:' in text:
        text = text.split('Post Views:')[0].strip()
    return text

load_dotenv()
router = APIRouter()

@router.get('/news/read', response_model=News)
def read_the_news(url: AnyUrl):
    try:
        res = requests.get(url)
        soup = BeautifulSoup(res.content, 'html.parser')

        judul = soup.find('h1', class_='titlePost').text.strip()
        tanggal = soup.find('time', class_='dateTime')['title']
        kategori = soup.find('a', class_='labelCategory').text.strip()
        gambar = soup.find('figure', class_='featuredImage').find('img')['src']
        penulis = soup.find('button', class_='popUP')['data-author']
        views_span = soup.find('span', class_='post-views-count')
        views = views_span.text.strip() if views_span else 'Tidak diketahui'
        isi_paragraf = soup.select('div.postBody p')
        isi_bersih = []

        for p in isi_paragraf:
            text = p.get_text(strip=True)
            cleaned = clean_paragraph(text)
            if cleaned:
                isi_bersih.append(cleaned)

        isi_berita = '\n\n'.join(isi_bersih)
        data = Data(title=judul, date=tanggal, category=kategori, writer=penulis, image=gambar, views=views, content=isi_berita)
        return News(status=status.HTTP_200_OK, author=os.getenv('AUTHOR_NAME'), data=data)
    except:
        raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail="Layanan tidak tersedia. Coba lagi nanti.")
