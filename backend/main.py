# backend/main.py

from fastapi import FastAPI
from typing import List
import feedparser # Librería para parsear feeds RSS
from pydantic import BaseModel, Field

# --- 1. Modelo de Datos con Pydantic ---
# Define la estructura de un item de noticia. FastAPI lo usará para
# validar, documentar y serializar los datos de respuesta.
class NewsItem(BaseModel):
    title: str = Field(..., description="El título de la noticia")
    link: str = Field(..., description="URL directa a la noticia original")
    summary: str = Field(..., description="Resumen o descripción corta de la noticia")
    published: str = Field(..., description="Fecha de publicación")
    image: str = Field(..., description="URL de la imagen de la noticia")

# --- 2. Lista de Fuentes RSS ---
# Añade aquí las URLs de los feeds RSS que quieras consultar.
RSS_FEEDS = {
    #"Google Noticias Chile": "https://news.google.com/rss?hl=es-419&gl=CL&ceid=CL:es-419",
    "SII Chile": "https://zeus.sii.cl/admin/rss/sii_ind_rss.xml"
}

# --- 3. Lógica del "Scraper" de RSS ---
def fetch_news() -> List[NewsItem]:
    """
    Recorre la lista de RSS_FEEDS, extrae las últimas noticias
    y las devuelve como una lista de objetos NewsItem.
    """
    all_news = []
    seen_titles = set()
    for source_name, url in RSS_FEEDS.items():
        try:
            feed = feedparser.parse(url)
            for entry in feed.entries:
                # Filtrar duplicados por título
                title = entry.get("title", "Sin título")
                if not isinstance(title, str):
                    title = str(title)
                if title in seen_titles:
                    continue
                seen_titles.add(title)

                # Mostrar solo la noticia principal de Google News (ignorar agrupados)
                if source_name == "Google Noticias Chile":
                    # Google News agrupa noticias en 'related_links', solo mostrar la principal
                    if 'related_links' in entry:
                        continue

                # Obtener imagen
                image_url = None
                # media_content
                if "media_content" in entry and entry["media_content"]:
                    img_candidate = entry["media_content"][0].get("url")
                    if isinstance(img_candidate, str):
                        image_url = img_candidate
                # media_thumbnail
                if not image_url and "media_thumbnail" in entry and entry["media_thumbnail"]:
                    img_candidate = entry["media_thumbnail"][0].get("url")
                    if isinstance(img_candidate, str):
                        image_url = img_candidate
                # links con type imagen
                if not image_url and "links" in entry:
                    for l in entry["links"]:
                        img_type = l.get("type", "")
                        if isinstance(img_type, str) and img_type.startswith("image"):
                            img_candidate = l.get("href")
                            if isinstance(img_candidate, str):
                                image_url = img_candidate
                                break
                # Imagen por defecto si no se encuentra o si la url está vacía
                if not image_url or not isinstance(image_url, str) or not image_url.startswith("http"):
                    image_url = "https://via.placeholder.com/400x200?text=Sin+Imagen"

                # Asegurar que todos los campos sean str
                link = entry.get("link", "#")
                if not isinstance(link, str):
                    link = str(link)
                summary = entry.get("summary", "No hay resumen disponible.")
                if not isinstance(summary, str):
                    summary = str(summary)
                published = entry.get("published", "Fecha no disponible")
                if not isinstance(published, str):
                    published = str(published)

                all_news.append(
                    NewsItem(
                        title=title,
                        link=link,
                        summary=summary,
                        published=published,
                        image=image_url
                    )
                )
        except Exception as e:
            print(f"Error al obtener noticias de {source_name}: {e}")
            continue # Si un feed falla, continuamos con el siguiente
    return all_news

# --- 4. Creación de la Aplicación FastAPI ---
app = FastAPI(
    title="API de Noticias RSS",
    description="Un microservicio que obtiene noticias de varias fuentes RSS y las expone a través de una API.",
    version="1.0.0"
)

# --- 5. Definición del Endpoint de la API ---
@app.get("/api/v1/news", response_model=List[NewsItem], summary="Obtener las últimas noticias")
def get_news():
    """
    Endpoint principal que devuelve una lista de las últimas noticias
    agregadas de todas las fuentes RSS.
    """
    news_list = fetch_news()
    return news_list