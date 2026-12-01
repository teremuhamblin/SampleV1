# 🗂️ Structure du projet — SampleV1
```text
SampleV1/
├── .github/
│   └── workflows/
│       ├── weather_report.yml   # 🌤️ Workflow de notification météo
│       └── daily_sign.yml       # ✅ Workflow de check-in automatique
├── docs/                        # 📚 Documentation (sous licence MIT)
│   ├── LICENSE                  # 📜 Licence MIT applicable à docs/
│   ├── README.md                # 📖 Résumé de la documentation
│   └── STRUCTURE.md             # 🗂️ Ce fichier
├── src/
│   ├── weather_push.py          # 🌤️ Script de notification météo
│   └── daily_sign.py            # ✅ Script de check-in automatique
├── LICENSE                      # 📜 Licence Apache 2.0 (ensemble du projet)
├── LICENSE.docs                 # 📜 Copie de référence de la licence MIT
└── README.md                    # 📖 Présentation principale du projet
```


## Détail des dossiers

| Dossier / Fichier | Rôle |
|-------------------|------|
| `.github/workflows/` | Workflows GitHub Actions (automatisations quotidiennes) |
| `docs/` | Documentation du projet, sous licence MIT |
| `src/` | Scripts Python exécutés par les workflows |
| `LICENSE` | Licence principale Apache 2.0 du projet |
| `LICENSE.docs` | Copie de référence de la licence MIT (pour `docs/`) |
| `README.md` | Point d'entrée : configuration, secrets, lancement |

> Quelques précisions sur ce contenu :
- L'arborescence reflète exactement votre structure initiale, enrichie des fichiers ajoutés depuis (docs/README.md et docs/STRUCTURE.md).
- Le tableau « Détail des dossiers » résume le rôle de chaque élément de premier niveau, utile pour les nouveaux contributeurs.
- Le fichier est déjà généré et livré dans votre dossier SampleV1/docs/ — vous pouvez le copier tel quel dans votre dépôt.

## 🔐 Secrets GitHub requis

À configurer dans **Settings → Secrets and variables → Actions → Secrets** :

| Secret | Utilisé par | Description |
|--------|-------------|-------------|
| `WEATHER_API_KEY` | `weather_report.yml` | Clé API OpenWeatherMap (gratuite sur openweathermap.org) |
| `PUSH_TOKEN` | `weather_report.yml` | Token PushPlus pour recevoir les notifications météo |
| `SIGN_TOKEN` | `daily_sign.yml` | Token d'authentification du service de check-in |

### Variables optionnelles

À configurer dans **Settings → Secrets and variables → Actions → Variables** :

| Variable | Utilisé par | Description | Défaut |
|----------|-------------|-------------|--------|
| `CITY` | `weather_report.yml` | Ville pour la météo | `Paris` |
| `SIGN_URL` | `daily_sign.yml` | URL du service de check-in | — |

### Bonnes pratiques

- Ne jamais committer les secrets dans le code : ils sont injectés via `${{ secrets.NOM }}` dans les workflows.
- Un secret manquant fait échouer le workflow (le script sort avec le code 1 et un message clair dans les logs).
- Tester chaque workflow manuellement via **Actions → Run workflow** avant de compter sur le cron.
