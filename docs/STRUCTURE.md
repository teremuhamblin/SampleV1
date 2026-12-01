# Structure du projet
```text
SampleV1/
├── .github/
│   └── workflows/
│       ├── weather_report.yml   # Workflow de notification météo
│       └── daily_sign.yml       # Workflow de check-in automatique
├── docs/                        # Documentation (sous licence MIT)
│   └── LICENSE                  # Texte de la licence MIT applicable à docs/
├── src/
│   ├── weather_push.py          # Script de notification météo
│   └── daily_sign.py            # Script de check-in automatique
├── LICENSE                      # Licence Apache 2.0 (ensemble du projet)
├── LICENSE.docs                 # Copie de référence de la licence MIT
└── README.md
```

### Comprendre l'expression cron
```text
┌───────────── minute (0-59)
│ ┌───────────── heure (0-23)
│ │ ┌───────────── jour du mois (1-31)
│ │ │ ┌───────────── mois (1-12)
│ │ │ │ ┌───────────── jour de la semaine (0-6, dimanche = 0)
│ │ │ │ │
* * * * *
```

Exemple : 30 8 * * * — exécution quotidienne à 8h30 (UTC).
