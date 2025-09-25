from fastapi import FastAPI,HTTPException
from pydantic import BaseModel
from datetime import date,datetime

app = FastAPI()

class Noticia(BaseModel):
    id: int 
    titulo: str
    resumen: str
    enlace: str
    fecha_publicacion: date
    id_categoria: int
    id_fuente: int
    id_fuente: int
    editado: bool = False
    fecha_edicion: datetime | None = None
    
class NoticiaUpdate(BaseModel):
    titulo: str
    resumen: str
    enlace: str
    fecha_publicacion: date
    id_categoria: int
    id_fuente: int