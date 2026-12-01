<div align="center">

# SampleV1
**Solution d'automatisation serverless basée sur GitHub Actions**

[![GitHub Actions](https://img.shields.io/badge/GitHub-Actions-blue?logo=githubactions)](https://github.com/features/actions)
[![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)](https://www.python.org/)
[![License: Apache 2.0](https://img.shields.io/badge/Licence-Apache_2.0-blue.svg)](LICENSE)
[![Docs: MIT](https://img.shields.io/badge/Docs-MIT-green.svg)](docs/LICENSE)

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
```

### Étape 3 : Configurer les secrets
1. Dans votre fork, accédez à Settings → Secrets and variables → Actions → New repository secret,
2. Puis ajoutez les quatre variables : appID, appSecret, openId et template_id.

### Étape 4 : Programmer l'exécution
1. Dans Actions → Notification météo → weather_report.yml,
2. Ajustez l'expression cron selon l'heure d'envoi souhaitée.

## Fonctionnalité 2 — *Check-in automatique*.
### Étape 1 : Récupérer le cookie d'authentification.

Ouvrez *www.jd.com* et affichez la console du navigateur (F12).

Activez le mode mobile (bascule d'appareil), puis actualisez la page.

Dans l'onglet Réseau (Network), sélectionnez la requête *m.jd.com* et copiez la valeur du champ Cookie.

### Étape 2 : Configurer le secret
Dans Settings → Secrets and variables → Actions → New repository secret.

Ajoutez une variable JD_COOKIE contenant le cookie récupéré.

### Étape 3 : Programmer l'exécution

Dans Actions → Check-in automatique → daily_sign.yml, ajustez l'expression cron selon vos besoins.

### Contribuer
Les contributions sont les bienvenues. Pour proposer une modification :
1. Forkez le projet
2. Créez une branche dédiée (git checkout -b feature/ma-fonctionnalite)
3. Committez vos changements (git commit -m 'Ajout d'une fonctionnalité')
4. Poussez la branche (git push origin feature/ma-fonctionnalite)
5. Ouvrez une Pull Request

### Licence
Ce projet est distribué sous licence Apache 2.0, à l'exception de la documentation.

- Chaque fichier source comporte un identifiant SPDX (SPDX-License-Identifier) indiquant la licence applicable.
- Consultez les fichiers de licence respectifs pour plus de détails.

### Remerciements
>Best-README-Template — structure du présent document
>Tech Papa Xia — tutoriel vidéo à l'origine du projet
>GitHub Actions — exécution gratuite des tâches automatisées
