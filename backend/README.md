# 📊 Agregador de Indicadores Económicos con FastAPI y Streamlit

![Python](https://img.shields.io/badge/Python-3.9%2B-blue?style=for-the-badge&logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-0.78%2B-green?style=for-the-badge&logo=fastapi)
![Streamlit](https://img.shields.io/badge/Streamlit-1.10%2B-red?style=for-the-badge&logo=streamlit)

Este proyecto demuestra la creación de una aplicación web completa con una arquitectura de microservicios desacoplada. Consiste en un **backend (FastAPI)** que actúa como un microservicio para obtener indicadores económicos desde fuentes RSS, y un **frontend (Streamlit)** que consume esta API para presentar los datos en un dashboard interactivo y visualmente atractivo.

---

## 📸 Captura de Pantalla

<!-- **ACCIÓN:** Saca una captura de pantalla de tu dashboard funcionando y ponla en la raíz del proyecto con el nombre "dashboard-demo.png" -->
!([Demo del Dashboard](https://ibb.co/zhMQ5Wfd))

---

## 🏛️ Arquitectura del Proyecto

El proyecto está dividido en dos componentes principales que se ejecutan de forma independiente:

1.  **Backend (`/backend`)**:
    *   Construido con **FastAPI**.
    *   Expone un único endpoint `/api/v1/news`.
    *   Utiliza la librería `feedparser` para leer y parsear múltiples feeds RSS de indicadores económicos.
    *   Valida los datos de salida utilizando modelos de Pydantic para garantizar una respuesta de API consistente.

2.  **Frontend (`/frontend`)**:
    *   Construido con **Streamlit**.
    *   Actúa como el cliente que consume la API del backend.
    *   Realiza una petición HTTP al endpoint del backend para obtener los datos.
    *   Presenta los indicadores en un formato de "tarjetas de métricas" utilizando CSS personalizado para una mejor experiencia de usuario.
    *   Maneja la localización de fechas para mostrarlas en español.

---

## 🛠️ Stack Tecnológico

*   **Backend:** FastAPI, Uvicorn, Feedparser, Pydantic.
*   **Frontend:** Streamlit, Requests.
*   **Lenguaje:** Python 3.9+

---

## ⚙️ Cómo Ejecutar el Proyecto Localmente

Para poner en marcha esta aplicación, necesitas ejecutar ambos servicios en terminales separadas.

1.  **Clona el repositorio:**
    ```bash
    git clone https://github.com/rodrigocabezasz/agregador-noticias-fastapi-streamlit.git
    cd agregador-noticias-fastapi-streamlit
    ```

2.  **Crea y activa un entorno virtual:**
    ```bash
    python -m venv venv
    .\venv\Scripts\activate
    ```

3.  **Instala todas las dependencias:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Inicia el Backend (Terminal 1):**
    Navega a la carpeta del backend y ejecuta Uvicorn.
    ```bash
    cd backend
    uvicorn main:app --reload
    ```
    *El backend estará disponible en `http://127.0.0.1:8000`.*

5.  **Inicia el Frontend (Terminal 2):**
    Abre una **nueva terminal**, activa el mismo entorno virtual, navega a la carpeta del frontend y ejecuta Streamlit.
    ```bash
    cd frontend
    streamlit run app.py
    ```
    *La aplicación se abrirá en tu navegador.*