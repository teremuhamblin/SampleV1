<div align="center">

# SampleV1
**Solution d'automatisation serverless basée sur GitHub Actions**

[![GitHub Actions](https://img.shields.io/badge/GitHub-Actions-blue?logo=githubactions)](https://github.com/features/actions)
[![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/Licence-MIT-green.svg)](LICENSE)

</div>

---

## À propos du projet

**SampleV1** est une solution d'automatisation légère qui exploite **GitHub Actions** pour exécuter des tâches planifiées sans infrastructure dédiée :

- **Notification météo quotidienne** — envoi automatisé via une plateforme de messagerie
- **Check-in automatique** — connexion quotidienne programmée sur un site web

Le principe repose sur l'exécution périodique de scripts Python déclenchés par des expressions `cron` au sein de GitHub Actions. Cette approche élimine totalement le besoin d'un serveur dédié ou d'un Raspberry Pi, tout en restant entièrement gratuite.

---

## Prérequis

| Élément | Description |
|---|---|
| Compte [GitHub](https://www.github.com/) | Hébergement et exécution des workflows |
| Compte sur le site cible | Requis pour les notifications et la connexion automatique |
| Infrastructure serveur | **Aucune** — l'exécution s'effectue intégralement sur GitHub |

---

## Installation

1. **Forkez ce dépôt** via le bouton `Fork` situé en haut à droite de la page.
2. **Activez les Actions** dans l'onglet correspondant de votre fork.

---

## Fonctionnalité 1 — Notification météo

### Étape 1 : Créer un compte de test

Scannez le QR code affiché à l'adresse suivante depuis l'application WeChat :

> https://mp.weixin.qq.com/debug/cgi-bin/sandbox?t=sandbox/login

### Étape 2 : Récupérer les identifiants

Quatre valeurs sont nécessaires au fonctionnement du workflow :

| Paramètre | Mode d'obtention |
|---|---|
| `appID` / `appSecret` | Affichés sur la page d'accueil du compte de test |
| `openId` | Le destinataire scanne le QR code de test ; l'identifiant apparaît dans la liste des utilisateurs |
| `template_id` | Généré lors de la création d'un modèle de message (contenu ci-dessous) |

**Contenu du modèle de message** (personnalisable) :

```text
Aujourd'hui : {{date.DATA}}
Région : {{region.DATA}}
Météo : {{weather.DATA}}
Température : {{temp.DATA}}
Direction du vent : {{wind_dir.DATA}}
Message du jour : {{today_note.DATA}}
