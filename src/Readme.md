# API Clima

Proyecto en Python para consultar el clima de una ciudad.

## Requisitos

- Python 3
- pip
- entorno virtual

## Instalación

```bash
git clone URL
cd api-clima
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Variables de entorno

Crear un archivo `.env`:

```env
API_KEY=demo_key
BASE_URL=https://api.openweathermap.org/data/2.5/weather
UNITS=metric
ENVIRONMENT=development
```

## Uso

```bash
python src/clima.py
```
instalacion
la buena profe