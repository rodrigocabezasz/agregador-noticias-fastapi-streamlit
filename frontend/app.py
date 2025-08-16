API_URL = "http://127.0.0.1:8000/api/v1/news"
# frontend/app.py

import streamlit as st
import requests
import re
import locale
from datetime import datetime

# --- FUNCIONES AUXILIARES ---
def formatear_fecha_a_espanol(fecha_str: str) -> str:
    """
    Convierte una fecha en formato string a un formato legible en español,
    probando múltiples formatos comunes de RSS.
    """
    # Lista de formatos a intentar, del más común al más específico
    formatos_posibles = [
        '%a, %d %b %Y %H:%M:%S %z',  # Formato estándar RSS (con día de la semana)
        '%d %b %Y %H:%M:%S %Z',      # Formato sin día de la semana y con nombre de zona horaria (ej: GMT)
        '%Y-%m-%dT%H:%M:%S%z',      # Formato ISO 8601
    ]
    
    try:
        # Intenta establecer el locale a español.
        try:
            locale.setlocale(locale.LC_TIME, 'es_ES.UTF-8')
        except locale.Error:
            locale.setlocale(locale.LC_TIME, 'Spanish_Spain')
    except locale.Error:
        print("No se pudo establecer el locale en español, se usará el formato por defecto.")

    # Limpia la fecha de posibles comas o espacios al inicio
    fecha_limpia = fecha_str.strip().lstrip(',')

    for formato in formatos_posibles:
        try:
            # Intenta parsear la fecha con el formato actual
            fecha_obj = datetime.strptime(fecha_limpia, formato)
            # Si tiene éxito, la formatea y la devuelve
            return fecha_obj.strftime('%d de %B de %Y')
        except ValueError:
            # Si falla, continúa con el siguiente formato
            continue
            
    # Si ningún formato funcionó, devuelve la fecha original para no romper la app.
    print(f"No se pudo formatear la fecha: '{fecha_str}' con los formatos conocidos.")
    return fecha_str
def formato_chileno(valor):
    valor = valor.replace('CLP -', '').replace('$', '').replace(' ', '').strip()
    if valor.count('.') > 0:
        partes = valor.rsplit('.', 1)
        valor = partes[0] + ',' + partes[1]
    return f"$ {valor}"

def load_custom_css():
    """Carga el CSS unificado para toda la aplicación."""
    st.markdown("""
        <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/5.15.3/css/all.min.css">
        <style>
            /* Tu excelente CSS personalizado aquí... (sin cambios) */
            .metric-row {
                display: flex !important;
                gap: 1.5rem;
                margin-bottom: 2rem;
                flex-wrap: wrap;
                justify-content: space-between;
                width: 100%;
            }
            .metric-card {
                flex: 1;
                min-width: 280px;
                max-width: 350px;
                border-radius: 12px;
                padding: 1.5rem;
                color: white;
                position: relative;
                overflow: hidden;
                box-shadow: 0 4px 12px rgba(0,0,0,0.15);
                transition: all 0.3s ease;
                height: 140px;
                display: flex;
                flex-direction: column;
                justify-content: space-between;
                margin: 0;
            }
            /* ... (resto de tu CSS) ... */
        </style>
    """, unsafe_allow_html=True)

# --- INICIO DE LA APP ---
st.set_page_config(
    page_title="Indicadores SII",
    page_icon="📊",
    layout="wide"
)

# Cargar CSS
load_custom_css()

# URL del Backend
API_URL = "http://127.0.0.1:8000/api/v1/news"

# Título principal
st.markdown("<h1 style='text-align: center; margin-bottom: 2rem;'>📊 Indicadores Económicos Diarios</h1>", unsafe_allow_html=True)

# Lógica para llamar a la API y mostrar los datos
try:
    response = requests.get(API_URL)
    
    if response.status_code == 200:
        news_items = response.json()
        
        if not news_items:
            st.warning("No se encontraron indicadores en este momento.")
        else:
            # Mostrar la fecha formateada
            fecha_original = news_items[0]['published']
            fecha_formateada = formatear_fecha_a_espanol(fecha_original)
            st.info(f"Indicadores para el día: {fecha_formateada}")

            # Mostrar los indicadores en cards visuales
            cols = st.columns(3)
            icons = ["💵", "📈", "🧾"]
            colors = ["#007bff", "#e83e8c", "#ffc107"]
            for i, item in enumerate(news_items[:3]):
                valor = formato_chileno(item['summary'])
                with cols[i]:
                    st.markdown(
                        f"""
                        <div style='background:{colors[i]};border-radius:12px;padding:1.5rem;color:white;box-shadow:0 4px 12px rgba(0,0,0,0.15);text-align:center;'>
                            <div style='font-size:2.5rem;'>{icons[i]}</div>
                            <div style='font-size:1.1rem;font-weight:600;'>{item['title']}</div>
                            <div style='font-size:2rem;font-weight:700;margin:0.5rem 0;'>{valor}</div>
                        </div>
                        """, unsafe_allow_html=True
                    )
    else:
        st.error(f"Error al conectar con la API. Código de estado: {response.status_code}")
        st.info("Asegúrate de que el backend de FastAPI esté corriendo.")

except requests.exceptions.ConnectionError:
    st.error("❌ No se pudo conectar con el backend.")
    st.info("Por favor, inicia el servidor de FastAPI para ver los indicadores.")