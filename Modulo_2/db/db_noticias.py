from datetime import datetime

noticias = [
    {
        "id": 1,
        "titulo": "Nuevo acuerdo internacional",
        "resumen": "Se firmó un tratado de cooperación entre varios países.",
        "enlace": "https://ejemplo.com/noticia1",
        "fecha_publicacion": "2025-09-18",
        "id_categoria": 1,
        "id_fuente": 2,
        "url_imagen": "https://ejemplo.com/imagenes/tratado.jpg",
        "editado": False,
        "fecha_edicion": None
    },
    {
        "id": 2,
        "titulo": "Avances en inteligencia artificial",
        "resumen": "Una nueva IA promete revolucionar la educación.",
        "enlace": "https://ejemplo.com/noticia2",
        "fecha_publicacion": "2025-09-19",
        "id_categoria": 2,
        "id_fuente": 3,
        "url_imagen": "https://ejemplo.com/imagenes/ia.jpg",
        "editado": True,
        "fecha_edicion": datetime.now().isoformat()
    },
    {
        "id": 3,
        "titulo": "Deportes: final de campeonato",
        "resumen": "El equipo local se coronó campeón tras una intensa final.",
        "enlace": "https://ejemplo.com/noticia3",
        "fecha_publicacion": "2025-09-20",
        "id_categoria": 3,
        "id_fuente": 1,
        "url_imagen": "https://ejemplo.com/imagenes/final.jpg",
        "editado": False,
        "fecha_edicion": None
    }
]

