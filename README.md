# URL Shortener API

![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)
![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat&logo=fastapi&logoColor=white)

Une API Web moderne pour créer et gérer des liens HTTPS raccourcis avec redirection automatique. Les données sont stockées dans des tables Grist.

## 🚀 Fonctionnalités

- ✅ **Création de liens courts** : Transformez des URLs longues en liens courts uniques
- ✅ **Redirection automatique** : Redirigez automatiquement vers l'URL originale
- ✅ **Stockage Grist** : Intégration complète avec Grist pour le stockage des données
- ✅ **Statistiques** : Suivi du nombre de clics par lien
- ✅ **API REST** : Architecture moderne avec FastAPI
- ✅ **Docker** : Conteneurisation pour un déploiement facile
- ✅ **HTTPS** : Prêt pour une utilisation sécurisée avec SSL/TLS

## 📋 Prérequis

- Python 3.11 ou supérieur
- Docker et Docker Compose
- Un compte Grist avec un document et une table configurés
- Une clé API Grist

## 🛠 Installation

### 1. Cloner le dépôt

```bash
git clone https://github.com/votre-organisation/url-shortener-api.git
cd url-shortener-api
```

### 2. Configurer l'environnement

Créez un fichier `.env` à partir du modèle :

```bash
cp .env.example .env
```

Éditez le fichier `.env` avec vos informations Grist :

```env
GRIST_API_KEY=votre_cle_api_grist
GRIST_DOC_ID=votre_document_id_grist
GRIST_TABLE_NAME=url_shortener  # Optionnel
```

### 3. Configurer Grist

1. Créez un nouveau document Grist ou utilisez un document existant
2. Créez une table nommée `url_shortener` (ou un autre nom si vous le spécifiez dans `.env`)
3. Ajoutez les colonnes suivantes à votre table :
   - `short_id` (Texte) - Identifiant unique court
   - `original_url` (Texte) - URL originale longue
   - `short_url` (Texte) - URL courte complète
   - `created_at` (Texte) - Date de création (format ISO)
   - `clicks` (Nombre) - Nombre de clics

### 4. Installer les dépendances (optionnel pour le développement)

```bash
pip install -r requirements.txt
```

## 🏃‍♂️ Exécution

### Développement

```bash
# Exécuter directement avec Uvicorn
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Production avec Docker

```bash
# Construire et démarrer le conteneur
docker-compose up -d

# Vérifier les logs
docker-compose logs -f

# Arrêter les services
docker-compose down
```

### Production avec Nginx (SSL)

```bash
# Démarrer avec Nginx comme reverse proxy
docker-compose --profile production up -d
```

## 📡 API Endpoints

### Base URL
```
https://links.bs.team
```

### Créer un lien court
```
POST /shorten
Content-Type: application/json

{
  "original_url": "https://example.com/very/long/url/to/shorten"
}

Réponse:
{
  "short_id": "abc123def",
  "short_url": "https://links.bs.team/abc123def",
  "original_url": "https://example.com/very/long/url/to/shorten",
  "created_at": "2024-01-15T10:30:00Z"
}
```

### Redirection
```
GET /{short_id}

Redirige automatiquement vers l'URL originale avec un code 301.
```

### Statistiques d'un lien
```
GET /stats/{short_id}

Réponse:
{
  "short_id": "abc123def",
  "original_url": "https://example.com/very/long/url/to/shorten",
  "short_url": "https://links.bs.team/abc123def",
  "created_at": "2024-01-15T10:30:00Z",
  "clicks": 42
}
```

### Health Check
```
GET /health

Réponse:
{
  "status": "healthy",
  "timestamp": "2024-01-15T10:30:00Z",
  "service": "URL Shortener API"
}
```

## 📄 Documentation API

La documentation interactive est disponible via :

- **Swagger UI** : `https://links.bs.team/docs`
- **ReDoc** : `https://links.bs.team/redoc`

## 🔧 Configuration

### Variables d'environnement

| Variable | Description | Défaut | Requise |
|----------|-------------|--------|---------|
| `GRIST_API_KEY` | Clé API pour Grist | - | ✅ |
| `GRIST_DOC_ID` | ID du document Grist | - | ✅ |
| `GRIST_TABLE_NAME` | Nom de la table Grist | `url_shortener` | ❌ |
| `APP_HOST` | Hôte de l'API | `0.0.0.0` | ❌ |
| `APP_PORT` | Port de l'API | `8000` | ❌ |
| `ENVIRONMENT` | Environnement | `development` | ❌ |
| `SHORT_DOMAIN` | Domaine pour les liens courts | `links.bs.team` | ❌ |

## 🧪 Tests

```bash
# Exécuter les tests
pytest tests/ -v

# Exécuter avec couverture
pytest tests/ --cov=app --cov-report=html
```

## 📦 Déploiement

### Déploiement manuel

1. Construire l'image Docker :
   ```bash
   docker build -t url-shortener-api:latest .
   ```

2. Exécuter le conteneur :
   ```bash
   docker run -d \
     --name url-shortener-api \
     -p 8000:8000 \
     -e GRIST_API_KEY=votre_cle_api \
     -e GRIST_DOC_ID=votre_document_id \
     url-shortener-api:latest
   ```

### Déploiement avec Docker Compose

```bash
# Démarrer les services
docker-compose up -d

# Mettre à jour
git pull
docker-compose down
docker-compose up -d --build
```

## 🔄 Mises à jour

1. Mettez à jour le code source :
   ```bash
   git pull origin main
   ```

2. Reconstruisez et redémarrez les conteneurs :
   ```bash
   docker-compose down
   docker-compose up -d --build
   ```

## 📊 Architecture

```
┌─────────────────────────────────────────────────┐
│                 Client (Browser, App)                │
└─────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────┐
│                    Nginx (SSL)                     │
│                  links.bs.team                     │
└─────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────┐
│                 FastAPI Application                 │
│                 (Docker Container)                 │
│  ┌─────────────┐  ┌─────────────────────────────┐  │
│  │   Routes    │  │    Grist Service             │  │
│  │  /shorten   │  │  - create_url_record         │  │
│  │  /{id}      │  │  - get_url_by_short_id       │  │
│  │  /stats/{id}│  │  - increment_clicks          │  │
│  └─────────────┘  └─────────────────────────────┘  │
└─────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────┐
│                    Grist API                        │
│  ┌─────────────────────────────────────────────┐  │
│  │                url_shortener                  │  │
│  │  ┌─────────┐ ┌──────────┐ ┌──────────────┐ │  │
│  │  │ short_id│ │original_ │ │   short_url  │ │  │
│  │  │         │ │   url    │ │              │ │  │
│  │  └─────────┘ └──────────┘ └──────────────┘ │  │
│  │  ┌─────────┐ ┌──────────┐ ┌──────────────┐ │  │
│  │  │created_ │ │  clicks  │ │      id       │ │  │
│  │  │   at    │ │          │ │              │ │  │
│  │  └─────────┘ └──────────┘ └──────────────┘ │  │
│  └─────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────┘
```

## 🤝 Contribution

1. Fork le dépôt
2. Créez une branche pour votre fonctionnalité (`git checkout -b feature/nouvelle-fonctionnalite`)
3. Commitez vos changements (`git commit -m 'Ajout de la nouvelle fonctionnalité'`)
4. Poussez vers la branche (`git push origin feature/nouvelle-fonctionnalité`)
5. Ouvrez une Pull Request

## 📜 Licence

Ce projet est sous licence MIT. Voir le fichier [LICENSE](LICENSE) pour plus de détails.

## 📞 Support

Pour toute question ou problème, veuillez ouvrir une issue sur GitHub.

---

**Développé avec ❤️ pour bs.team**
