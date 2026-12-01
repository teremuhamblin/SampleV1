#!/usr/bin/env python3
"""🌤️ Script de notification météo quotidienne.

Lit la météo d'une ville via OpenWeatherMap et envoie une notification
push via PushPlus (ou affiche le résultat si aucun token n'est défini).
"""

import os
import sys
from datetime import datetime

import requests

WEATHER_API_KEY = os.getenv("WEATHER_API_KEY", "")
PUSH_TOKEN = os.getenv("PUSH_TOKEN", "")
CITY = os.getenv("CITY", "Paris")

WEATHER_URL = "https://api.openweathermap.org/data/2.5/weather"
PUSH_URL = "https://www.pushplus.plus/send"


def get_weather(city: str) -> dict:
    if not WEATHER_API_KEY:
        raise SystemExit("Erreur : la variable WEATHER_API_KEY n'est pas définie.")
    resp = requests.get(
        WEATHER_URL,
        params={"q": city, "appid": WEATHER_API_KEY, "units": "metric", "lang": "fr"},
        timeout=30,
    )
    resp.raise_for_status()
    return resp.json()


def format_message(data: dict) -> str:
    city = data.get("name", CITY)
    main = data.get("main", {})
    weather = data.get("weather", [{}])[0].get("description", "inconnue")
    temp = main.get("temp", "N/A")
    feels = main.get("feels_like", "N/A")
    humidity = main.get("humidity", "N/A")
    return (
        f"🌤️ Météo du {datetime.now():%d/%m/%Y} — {city}\n"
        f"Conditions : {weather}\n"
        f"Température : {temp}°C (ressenti {feels}°C)\n"
        f"Humidité : {humidity}%"
    )


def send_push(title: str, content: str) -> None:
    if not PUSH_TOKEN:
        print("Aucun PUSH_TOKEN défini, affichage de la notification :")
        print(content)
        return
    resp = requests.post(
        PUSH_URL,
        json={"token": PUSH_TOKEN, "title": title, "content": content, "template": "txt"},
        timeout=30,
    )
    resp.raise_for_status()
    print("Notification envoyée avec succès.")


def main() -> int:
    try:
        data = get_weather(CITY)
        content = format_message(data)
        send_push(f"🌤️ Météo — {CITY}", content)
        return 0
    except Exception as exc:
        print(f"Échec de la notification météo : {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
