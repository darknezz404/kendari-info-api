from fastapi import FastAPI, Request
from fastapi.responses import RedirectResponse
from dotenv import load_dotenv
from app.routers.new import router as terkini
from app.routers.trending import router as trending
from app.routers.baca import router as baca
from app.routers.category import router as category
from app.routers.search import router as search
import os

load_dotenv()
api = FastAPI(
    title=os.getenv('API_NAME'),
    description=os.getenv('DESC_API'),
    version='1.0.0',
    docs_url=None,
    redoc_url='/help',
    openapi_url='/openapi.jspn'
)

api.include_router(terkini, tags=["News"])
api.include_router(trending, tags=["News"])
api.include_router(baca, tags=["News"])
api.include_router(category, tags=["News"])
api.include_router(search, tags=["News"])

@api.get('/not-found', include_in_schema=False)
def page_not_found():
    return {"status": 404, "message": "Page not found."}

@api.exception_handler(404)
async def handler_404(request: Request, exc):
    return RedirectResponse(url='/not-found')

@api.get('/', include_in_schema=False)
def root():
    return {"message": "Kendari Info API is ready."}
