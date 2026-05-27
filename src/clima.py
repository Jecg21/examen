import os
from dotenv import load_dotenv
import requests

load_dotenv()

API_KEY = os.getenv("API_KEY")
BASE_URL = os.getenv("BASE_URL")
UNITS = os.getenv("UNITS")


def get_clima(ciudad1):
    """
    Obtiene el clima actual de una ciudad usando OpenWeatherMap API.
    """

    params = {
        "q": ciudad1,
        "appid": API_KEY,
        "units": UNITS
    }

    response = requests.get(BASE_URL, params=params, timeout=10)

    return response.json()


if __name__ == "__main__":
    ciudad = input("Ingrese una ciudad: ")

    datos = get_clima(ciudad)

    print(datos)