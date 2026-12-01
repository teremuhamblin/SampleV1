#!/usr/bin/env python3
"""✅ Script de check-in (sign-in) automatique quotidien.

Envoie une requête de check-in vers l'URL configurée (SIGN_URL)
en utilisant le token fourni (SIGN_TOKEN).
"""

import os
import sys
from datetime import datetime

import requests

SIGN_TOKEN = os.getenv("SIGN_TOKEN", "")
SIGN_URL = os.getenv("SIGN_URL", "")


def daily_sign() -> int:
    if not SIGN_URL or not SIGN_TOKEN:
        print("Erreur : SIGN_URL et SIGN_TOKEN doivent être définis.", file=sys.stderr)
        return 1

    headers = {
        "Authorization": f"Bearer {SIGN_TOKEN}",
        "User-Agent": "SampleV1-daily-sign/1.0",
    }
    try:
        resp = requests.post(SIGN_URL, headers=headers, timeout=30)
        resp.raise_for_status()
        print(f"✅ Check-in réussi le {datetime.now():%d/%m/%Y à %H:%M:%S}.")
        print(f"Réponse : {resp.text[:200]}")
        return 0
    except requests.RequestException as exc:
        print(f"❌ Échec du check-in : {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(daily_sign())
