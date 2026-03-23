# Beer API — FastAPI + SQLAlchemy ORM

Exercice : construire une API REST pour des bières en utilisant FastAPI et SQLAlchemy ORM.

## Démarrage

### Prérequis

- Docker Desktop (ou Docker Engine)

### Commandes

| Commande | Description |
|---|---|
| `make start` | Construit et démarre le projet, installe les dépendances, lance le serveur |
| `make db` | Réinitialise la base de données et charge les données d'exemple (supprime tout et rejoue les migrations) |
| `make stop` | Arrête et supprime les conteneurs et les volumes |

### Pas à pas

1. Démarrer le projet :
   ```bash
   make start
   ```
   Laisser ce terminal ouvert (uvicorn tourne avec `--reload`).

2. Dans un second terminal, initialiser la base de données avec les données d'exemple :
   ```bash
   make db
   ```

3. Ouvrir http://localhost:8000/docs pour explorer l'API via Swagger UI.

Pour tout arrêter :
```bash
make stop
```

## Schéma de la base de données

```mermaid
erDiagram
    BREWERIES {
        int id PK
        string name "unique, varchar(150)"
    }

    BEERS {
        int id PK
        string name "varchar(200)"
        string country "varchar(100)"
        int brewery_id FK "nullable"
    }

    TAGS {
        int id PK
        string name "unique, varchar(50)"
    }

    BEER_TAGS {
        int beer_id PK, FK
        int tag_id  PK, FK
    }

    BREWERIES ||--o{ BEERS : "brewery_id (optionnel)"
    BEERS     ||--o{ BEER_TAGS : "beer_id"
    TAGS      ||--o{ BEER_TAGS : "tag_id"
```

## Exercice

### Étape 1 — Relationships ORM

Les modèles dans `app/models.py` définissent les tables et les clés étrangères, mais les relationships SQLAlchemy sont à compléter.

Ajouter les relationships suivantes :

| Modèle | Attribut | Description |
|---|---|---|
| `Brewery` | `beers` | liste des bières de la brasserie |
| `Beer` | `brewery` | brasserie associée (ou `None`) |
| `Beer` | `beer_tags` | liste des `BeerTag` de la bière |
| `Tag` | `beer_tags` | liste des `BeerTag` du tag |
| `BeerTag` | `beer` | bière associée |
| `BeerTag` | `tag` | tag associé |

### Étape 2 — Schémas et routes

Implémenter les routes suivantes dans `app/routes.py` et les schémas Pydantic correspondants dans `app/schemas.py`.

---

### `GET /beers`

Retourne la liste de toutes les bières (nom uniquement).
Supporte les paramètres de requête optionnels suivants :

- `country` : filtre les bières par pays
- `with_brewery` : si `true`, retourne uniquement les bières associées à une brasserie ; si `false`, retourne uniquement les bières sans brasserie

Exemple de réponse :
```json
[
  { "id": 1, "name": "Mont Blanc Blonde" },
  { "id": 3, "name": "Leffe Blonde" }
]
```

---

### `GET /beers/{id}`

Retourne les détails d'une bière spécifique, incluant son nom, son pays, sa brasserie (si elle en a une) et ses tags.

Exemple de réponse :
```json
{
  "id": 3,
  "name": "Leffe Blonde",
  "country": "Belgium",
  "brewery": "Leffe",
  "tags": ["blonde", "forte"]
}
```

- `brewery` vaut `null` si la bière n'a pas de brasserie.
- `tags` est une liste vide si la bière n'a pas de tags.
- Retourne `404` si la bière n'existe pas.

---

### `GET /tags`

Retourne la liste de tous les tags disponibles.

Exemple de réponse :
```json
[
  { "id": 1, "name": "blonde" },
  { "id": 2, "name": "brune" }
]
```

---

### `DELETE /beers/{id}`

Supprime une bière spécifique de la base de données.

- Retourne `204 No Content` en cas de succès.
- Retourne `404` si la bière n'existe pas.

---

### `POST /beers`

Crée une nouvelle bière.

Corps de la requête :
```json
{
  "name": "Ma Nouvelle Bière",
  "country": "France",
  "brewery_id": 2,
  "tag_ids": [1, 3]
}
```

- `brewery_id` est optionnel.
- `tag_ids` est optionnel (liste vide par défaut).
- Retourne `404` si `brewery_id` ou l'un des `tag_ids` n'existe pas.
- Retourne `201 Created` avec la bière créée.

---

### `PUT /beers/{id}`

Met à jour le nom d'une bière spécifique.

Corps de la requête :
```json
{
  "name": "Nouveau Nom de Bière"
}
```

- Retourne `404` si la bière n'existe pas.

---

## Structure du projet

- `app/main.py` — application FastAPI
- `app/db.py` — moteur de base de données, session, `init_db` (réinitialise et charge les données)
- `app/models.py` — modèles ORM SQLAlchemy
- `app/schemas.py` — schémas Pydantic (**à compléter**)
- `app/routes.py` — routes de l'API (**à compléter**)
- `Dockerfile` + `docker-compose.yml`
- `pyproject.toml`
- `Makefile`
