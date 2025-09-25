import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_create_news_success():
    response = client.post(
        "/news/",
        json={
            "title": "Noticia Importante",
            "content": "Este es el contenido detallado de la noticia, tiene más de 20 caracteres.",
            "author": "Brandon"
        }
    )
    assert response.status_code == 201
    data = response.json()
    assert data["id"] == 1
    assert data["title"] == "Noticia Importante"
    assert "created_at" in data

def test_create_news_missing_field():
    response = client.post(
        "/news/",
        json={
            "title": "Falta contenido",
            "author": "Brandon"
        }
    )
    assert response.status_code == 422  # campo faltante

def test_create_news_short_title():
    response = client.post(
        "/news/",
        json={
            "title": "Hey",
            "content": "Contenido suficientemente largo para pasar la validación.",
            "author": "Brandon"
        }
    )
    assert response.status_code == 422

def test_create_news_short_content():
    response = client.post(
        "/news/",
        json={
            "title": "Titulo válido",
            "content": "Muy corto",
            "author": "Brandon"
        }
    )
    assert response.status_code == 422

def test_create_news_duplicate_title():
    # La primera debe funcionar
    client.post(
        "/news/",
        json={
            "title": "Duplicada",
            "content": "Contenido válido y suficientemente largo para pasar la validación.",
            "author": "Brandon"
        }
    )
    # La segunda debe fallar
    response = client.post(
        "/news/",
        json={
            "title": "Duplicada",
            "content": "Otro contenido largo válido.",
            "author": "Ana"
        }
    )
    assert response.status_code == 409
    assert response.json()["detail"] == "Ya existe una noticia con este título"

def test_get_news_success():
    response = client.get("/news/1")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == 1
    assert data["title"] == "Noticia Importante"

def test_get_news_not_found():
    response = client.get("/news/999")
    assert response.status_code == 404
    assert response.json()["detail"] == "Noticia no encontrada"
