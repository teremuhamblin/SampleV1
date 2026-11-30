<div align="center">

# SampleV1 🚀
_Un mini-projet d'automatisation sans serveur avec GitHub Actions_

---
---

[![GitHub Actions](https://img.shields.io/badge/GitHub-Actions-blue?logo=githubactions)](https://github.com/features/actions)
[![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

</div>

---
---

## 📖 À propos du projet

**SampleV1** est un mini-projet qui utilise **GitHub Actions** pour exécuter gratuitement des tâches automatisées, sans serveur :

- 🌤️ **Notification générale**(*envoyée via un site web*)
- ✅ **Check-in automatique** (*connexion quotidienne sur un site web*)

Le principe est simple : GitHub Actions exécute un script Python à intervalles réguliers (expression `cron`), ce qui remplace totalement un serveur ou un Raspberry Pi.

## 🧰 Prérequis

- Un compte [GitHub](https://www.github.com/)
- Un compte [site web](https://www.google.fr/) (pour la notification et la connexion automatique)
- Aucun serveur requis — tout tourne gratuitement sur GitHub

## ⚙️ Installation

1. **Forkez ce dépôt** en cliquant sur le bouton `Fork` en haut à droite de la page.
2. Activez les **Actions** dans l'onglet du même nom de votre fork.

## 🌤️ Fonctionnalité 1 : Notification météo

### Étape 1 — Créer un compte de test WeChat

Scannez le QR code avec WeChat à l'adresse suivante :
👉 https://mp.weixin.qq.com/debug/cgi-bin/sandbox?t=sandbox/login

### Étape 2 — Récupérer les 4 valeurs nécessaires

| Valeur | Comment l'obtenir |
|---|---|
| `appID` / `appSecret` | Affichés sur la page d'accueil du compte de test |
| `openId` | Le destinataire scanne le QR code de test ; il apparaît dans la liste des utilisateurs |
| `template_id` | Créez un modèle de test avec le contenu ci-dessous |

Contenu du modèle (personnalisable) :

```copy
Aujourd'hui : {{date.DATA}}
Région : {{region.DATA}}
Météo : {{weather.DATA}}
Température : {{temp.DATA}}
Direction du vent : {{wind_dir.DATA}}
Message du jour : {{today_note.DATA}}
```

### Étape 3 — Configurer les secrets

Dans votre fork : **Settings** → **Secrets and variables** → **Actions** → **New repository secret**, puis ajoutez les 4 valeurs (`appID`, `appSecret`, `openId`, `template_id`).

### Étape 4 — Programmer l'exécution

Dans **Actions** → **Notification météo** → `weather_report.yml`, modifiez l'expression `cron` pour choisir l'heure d'envoi.

## ✅ Fonctionnalité 2 : Check-in automatique

### Étape 1 — Récupérer le cookie

1. Ouvrez www.jd.com et appuyez sur **F12** (console du navigateur).
2. Activez le **mode mobile** (bascule d'appareil), puis actualisez la page.
3. Dans l'onglet **Réseau (Network)** → `m.jd.com`, copiez la valeur du **Cookie**.

### Étape 2 — Configurer le secret

Dans **Settings** → **Secrets and variables** → **Actions** → **New repository secret**, ajoutez `JD_COOKIE` avec le cookie récupéré.

### Étape 3 — Programmer l'exécution

Dans **Actions** → **Check-in automatique** → `daily_sign.yml`, modifiez l'expression `cron`.

## 📁 Structure du projet

```
SampleV1/
├── .github/
│   └── workflows/
│       ├── weather_report.yml   # Notification météo
│       └── daily_sign.yml       # Check-in automatique
├── src/
│   ├── weather_push.py          # Script météo
│   └── daily_sign.py            # Script de check-in
└── README.md
```

## 🗓️ Comprendre l'expression cron

```text
┌───────────── minute (0-59)
│ ┌───────────── heure (0-23)
│ │ ┌───────────── jour du mois (1-31)
│ │ │ ┌───────────── mois (1-12)
│ │ │ │ ┌───────────── jour de la semaine (0-6, dimanche = 0)
│ │ │ │ │
* * * * *
```

Exemple : `30 8 * * *` → exécution tous les jours à 8h30 (UTC).

## 🤝 Contribuer

Les contributions sont les bienvenues !

1. Forkez le projet
2. Créez une branche (`git checkout -b feature/ma-fonctionnalite`)
3. Commitez vos changements (`git commit -m 'Ajout d'une fonctionnalité'`)
4. Poussez la branche (`git push origin feature/ma-fonctionnalite`)
5. Ouvrez une Pull Request

## 📜 Licence

Distribué sous licence MIT. Voir le fichier `LICENSE` pour plus d'informations.

## 🙏 Remerciements

- [Best-README-Template](https://github.com/othneildrew/Best-README-Template) — structure de ce README
- [Tech Papa Xia](https://www.bilibili.com/video/BV11e411i7Xx/) — tutoriel vidéo d'origine
- [GitHub Actions](https://github.com/features/actions) — exécution gratuite des tâches
```

