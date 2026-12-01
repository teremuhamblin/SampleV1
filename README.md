<div align="center">

# 🚀 SampleV1

### _L'automatisation serverless, simple comme un commit_

**Solution d'automatisation basée sur GitHub Actions — zéro serveur, zéro coût**

[![GitHub Actions](https://img.shields.io/badge/GitHub-Actions-blue?logo=githubactions&style=for-the-badge)](https://github.com/features/actions)
[![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white&style=for-the-badge)](https://www.python.org/)
[![License: Apache 2.0](https://img.shields.io/badge/Licence-Apache_2.0-blue?logo=apache&style=for-the-badge)](LICENSE)
[![Docs: MIT](https://img.shields.io/badge/Docs-MIT-green?logo=openaccess&style=for-the-badge)](docs/LICENSE)

</div>

---

## 📑 Sommaire

- [🎯 À propos du projet](#-à-propos-du-projet)
- [🏗️ Architecture](#️-architecture)
- [📋 Prérequis](#-prérequis)
- [⚡ Installation express](#-installation-express)
- [🌤️ Fonctionnalité 1 — Notification météo](#️-fonctionnalité-1--notification-météo)
- [✅ Fonctionnalité 2 — Check-in automatique](#-fonctionnalité-2--check-in-automatique)
- [📁 Structure du projet](#-structure-du-projet)
- [⏰ Comprendre l'expression cron](#-comprendre-lexpression-cron)
- [🤝 Contribuer](#-contribuer)
- [📜 Licences](#-licences)
- [🙏 Remerciements](#-remerciements)

---

## 🎯 À propos du projet

> 💡 **En un coup d'œil** — SampleV1 transforme GitHub Actions en plateforme d'automatisation gratuite : vos tâches quotidiennes s'exécutent seules, sans serveur, sans Raspberry Pi, sans frais.

**SampleV1** est une solution d'automatisation légère qui exploite **GitHub Actions** pour exécuter des tâches planifiées sans infrastructure dédiée :

| 🌤️ | **Notification météo quotidienne** | Envoi automatisé via une plateforme de messagerie |
|---|---|---|
| ✅ | **Check-in automatique** | Connexion quotidienne programmée sur un site web |

Le principe repose sur l'exécution périodique de scripts Python déclenchés par des expressions `cron` au sein de GitHub Actions. Cette approche élimine totalement le besoin d'un serveur dédié, tout en restant **entièrement gratuite**.

---

## 🏗️ Architecture

> 🔍 **Comment ça marche ?** — Un workflow déclenché par `cron` exécute un script Python qui communique avec les services externes. GitHub fait office de planificateur et d'environnement d'exécution.

```mermaid
flowchart LR
    A[⏰ Cron GitHub Actions] --> B{Workflow déclenché}
    B -->|weather_report.yml| C[🐍 weather_push.py]
    B -->|daily_sign.yml| D[🐍 daily_sign.py]
    C --> E[🌐 API météo]
    C --> F[📨 Plateforme de notification]
    D --> G[🔐 Cookie d'authentification]
    G --> H[🌐 Site cible - Check-in]
    F --> I[📱 Utilisateur notifié]
    H --> J[✅ Check-in validé]

    style A fill:#1f6feb,color:#fff
    style C fill:#ffd43b,color:#000
    style D fill:#ffd43b,color:#000
    style I fill:#2da44e,color:#fff
    style J fill:#2da44e,color:#fff
```

---

## 📋 Prérequis

> ⚠️ **Important** — Aucune infrastructure n'est requise : tout s'exécute gratuitement sur GitHub.

| Élément | Description | Obligatoire |
|---|---|:---:|
| 💻 Compte [GitHub](https://www.github.com/) | Hébergement et exécution des workflows | ✅ |
| 🌐 Compte sur le site cible | Requis pour les notifications et la connexion automatique | ✅ |
| 🖥️ Infrastructure serveur | **Aucune** — l'exécution s'effectue intégralement sur GitHub | ❌ |

---

## ⚡ Installation express

> 🚀 **Deux minutes suffisent** — Forkez, activez, automatisez.

1. 🍴 **Forkez ce dépôt** via le bouton `Fork` situé en haut à droite de la page.
2. 🔌 **Activez les Actions** dans l'onglet correspondant de votre fork.

```mermaid
flowchart LR
    A[🍴 Fork] --> B[🔌 Activer Actions] --> C[🔑 Configurer les secrets] --> D[⏰ Programmer le cron] --> E[🎉 Automatisation active]

    style A fill:#1f6feb,color:#fff
    style E fill:#2da44e,color:#fff
```

---

## 🌤️ Fonctionnalité 1 — Notification météo

> 📬 **Objectif** — Recevez chaque matin un bulletin météo personnalisé directement sur votre messagerie, sans lever le petit doigt.

### Étape 1 : Créer un compte de test 🧪

Scannez le QR code affiché à l'adresse suivante depuis l'application WeChat :

> 🔗 **Lien du compte de test** : https://mp.weixin.qq.com/debug/cgi-bin/sandbox?t=sandbox/login

### Étape 2 : Récupérer les identifiants 🔑

Quatre valeurs sont nécessaires au fonctionnement du workflow :

| Paramètre | Mode d'obtention |
|---|---|
| `appID` / `appSecret` | 🏠 Affichés sur la page d'accueil du compte de test |
| `openId` | 📱 Le destinataire scanne le QR code de test ; l'identifiant apparaît dans la liste des utilisateurs |
| `template_id` | 📝 Généré lors de la création d'un modèle de message (contenu ci-dessous) |

**Contenu du modèle de message** (personnalisable) :

```text
Aujourd'hui : {{date.DATA}}
Région : {{region.DATA}}
Météo : {{weather.DATA}}
Température : {{temp.DATA}}
Direction du vent : {{wind_dir.DATA}}
Message du jour : {{today_note.DATA}}
```

### Étape 3 : Configurer les secrets 🔐

1. Dans votre fork, accédez à **Settings** → **Secrets and variables** → **Actions** → **New repository secret**.
2. Ajoutez les quatre variables : `appID`, `appSecret`, `openId` et `template_id`.

### Étape 4 : Programmer l'exécution ⏰

1. Dans **Actions** → **Notification météo** → `weather_report.yml`.
2. Ajustez l'expression `cron` selon l'heure d'envoi souhaitée.

---

## ✅ Fonctionnalité 2 — Check-in automatique

> 🎯 **Objectif** — Ne ratez plus jamais une connexion quotidienne : le check-in s'effectue automatiquement, chaque jour, à l'heure choisie.

### Étape 1 : Récupérer le cookie d'authentification 🍪

1. 🌐 Ouvrez [www.jd.com](https://www.jd.com) et affichez la console du navigateur (**F12**).
2. 📱 Activez le **mode mobile** (bascule d'appareil), puis actualisez la page.
3. 🕵️ Dans l'onglet **Réseau (Network)**, sélectionnez la requête `m.jd.com` et copiez la valeur du champ **Cookie**.

### Étape 2 : Configurer le secret 🔐

1. Dans **Settings** → **Secrets and variables** → **Actions** → **New repository secret**.
2. Ajoutez une variable `JD_COOKIE` contenant le cookie récupéré.

### Étape 3 : Programmer l'exécution ⏰

Dans **Actions** → **Check-in automatique** → `daily_sign.yml`, ajustez l'expression `cron` selon vos besoins.

### 📖 Guide complet :
[docs/CONFIGURATION.md](docs/CONFIGURATION.md)

---

## 📁 Structure du projet

> 🗂️ **Vue d'ensemble** — Une organisation claire : un workflow par fonctionnalité, un script par tâche.

```text
SampleV1/
├── .github/
│   └── workflows/
│       ├── weather_report.yml   # 🌤️ Workflow de notification météo
│       └── daily_sign.yml       # ✅ Workflow de check-in automatique
├── docs/                        # 📚 Documentation (sous licence MIT)
│   └── LICENSE                  # 📜 Texte de la licence MIT applicable à docs/
├── src/
│   ├── weather_push.py          # 🌤️ Script de notification météo
│   └── daily_sign.py            # ✅ Script de check-in automatique
├── LICENSE                      # 📜 Licence Apache 2.0 (ensemble du projet)
├── LICENSE.docs                 # 📜 Copie de référence de la licence MIT
└── README.md
```

---

## ⏰ Comprendre l'expression cron

> 🧠 **La clé de la planification** — Cinq champs, une infinité de planifications possibles.

```text
┌───────────── minute (0-59)
│ ┌───────────── heure (0-23)
│ │ ┌───────────── jour du mois (1-31)
│ │ │ ┌───────────── mois (1-12)
│ │ │ │ ┌───────────── jour de la semaine (0-6, dimanche = 0)
│ │ │ │ │
* * * * *
```

**Exemple :** `30 8 * * *` — exécution quotidienne à 8h30 (UTC).

| Expression | Signification |
|---|---|
| `30 8 * * *` | 🌅 Tous les jours à 8h30 (UTC) |
| `0 */2 * * *` | 🔁 Toutes les 2 heures |
| `0 12 * * 1-5` | 💼 Du lundi au vendredi à 12h00 (UTC) |

---

## 🤝 Contribuer

> 💪 **Votre contribution compte** — Chaque pull request améliore le projet pour toute la communauté.

Les contributions sont les bienvenues. Pour proposer une modification :

1. 🍴 Forkez le projet
2. 🌿 Créez une branche dédiée (`git checkout -b feature/ma-fonctionnalite`)
3. 💾 Committez vos changements (`git commit -m 'Ajout d'une fonctionnalité'`)
4. 📤 Poussez la branche (`git push origin feature/ma-fonctionnalite`)
5. 🔀 Ouvrez une **Pull Request**

---

## 📜 Licences

> ⚖️ **Double licence, zéro ambiguïté** — Chaque périmètre du projet dispose de sa propre licence, clairement identifiée.

Ce projet est distribué sous licence **Apache 2.0**, à l'exception de la documentation.

| Périmètre | Licence | Fichier |
|---|---|---|
| 💻 Code source, workflows et ensemble du projet | Apache 2.0 | [`LICENSE`](LICENSE) |
| 📚 Dossier `docs/` et documentation | MIT | [`docs/LICENSE`](docs/LICENSE) |

- Chaque fichier source comporte un identifiant SPDX (`SPDX-License-Identifier`) indiquant la licence applicable.
- Consultez les fichiers de licence respectifs pour plus de détails.

---

## 🙏 Remerciements

> 🌟 **Un grand merci** — Ce projet s'appuie sur les ressources et le travail de la communauté.

- 📄 [Best-README-Template](https://github.com/othneildrew/Best-README-Template) — structure du présent document
- 🎬 [Tech Papa Xia](https://www.bilibili.com/video/BV11e411i7Xx/) — tutoriel vidéo à l'origine du projet
- ⚙️ [GitHub Actions](https://github.com/features/actions) — exécution gratuite des tâches automatisées

---

<div align="center">

**⭐ Si ce projet vous est utile, pensez à lui laisser une étoile ! ⭐**

</div>
