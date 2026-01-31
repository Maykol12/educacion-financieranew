# Simulador Financiero para Educación Financiera

Este proyecto es un simulador financiero web simple para jóvenes emprendedores.

## Cómo ejecutar

1. Clona el repositorio y entra al directorio.
2. Crea un entorno virtual: `python -m venv venv`
3. Activa el entorno: `.\venv\Scripts\activate` (en Windows)
4. Instala las dependencias: `pip install -r requirements.txt`
5. Configura la base de datos inicial: `python setup_db.py`
6. Opcional: Pobla la base de datos con casos adicionales: `python populate_cases.py`
7. Ejecuta la aplicación: `python run.py`
8. Abre tu navegador en: `http://localhost:5000`

## Tecnologías usadas

- Backend: Python + Flask
- Frontend: HTML, CSS, JavaScript
- Base de datos: SQLite

## Estructura del proyecto

- `app/`: Código de la aplicación Flask
- `static/`: Archivos estáticos (CSS, JS)
- `templates/`: Plantillas HTML
- `tests/`: Pruebas