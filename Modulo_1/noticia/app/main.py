from fastapi import FastAPI, HTTPException, status
from app.models import News, NewsCreate
from datetime import datetime

app = FastAPI(title="API Noticias")

# Simulación de base de datos en memoria
fake_db = []

@app.get("/news/", response_model=list[News])
def list_news():
    return fake_db

@app.post("/news/", response_model=News, status_code=status.HTTP_201_CREATED)
def create_news(news: NewsCreate):
    # Check for duplicate title
    for n in fake_db:
        if n.title == news.title:
            raise HTTPException(status_code=409, detail="Ya existe una noticia con este título")
    new_id = len(fake_db) + 1
    new_news = News(id=new_id, created_at=datetime.utcnow(), **news.model_dump())
    fake_db.append(new_news)
    return new_news

@app.get("/news/{news_id}", response_model=News)
def get_news(news_id: int):
    for n in fake_db:
        if n.id == news_id:
            return n
    raise HTTPException(status_code=404, detail="Noticia no encontrada")
