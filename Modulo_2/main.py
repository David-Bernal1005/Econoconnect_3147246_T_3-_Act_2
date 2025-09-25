from fastapi import FastAPI,HTTPException
from db.db_noticias import noticias
from models.Noticias import NoticiaUpdate
from datetime import date,datetime

app = FastAPI()

@app.get("/get_noticia/{id}")
def tomar_noticia(id: int ):
    for noticia in noticias:
        if noticia["id"] == id:
            return noticia
    raise HTTPException(status_code=404, detail= "Noticia no encontrada")
    

@app.put("/editar_noticia/{id}")
def editar_Noticia(id: int, dato: NoticiaUpdate):
    for noticia in noticias:
        if noticia["id"] == id:
            noticia["titulo"] = dato.titulo
            noticia["resumen"] = dato.resumen
            noticia["enlace"] = dato.enlace
            noticia["fecha_publicacion"] = dato.fecha_publicacion
            noticia["id_categoria"] = dato.id_categoria
            noticia["id_fuente"] = dato.id_fuente
            noticia["editado"] = True
            noticia["fecha_edicion"] = datetime.now().isoformat()
            return {"mensaje": "noticias editada correctamente", "noticia":noticia}
    
    raise HTTPException(status_code=404, detail= "Noticia no encontrada")