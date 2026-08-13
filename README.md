# wine_etl

Pipeline ETL (Extract, Transform, Load) en Python pour les datasets UCI **Wine** et **Wine Quality (red)**, avec chargement final dans une base PostgreSQL cloud **Neon**.

Réalisé dans le cadre du TP ETL Python, Master 1 Big Data, Université ISM.

## Contenu

- **Extract** : téléchargement des données depuis UCI, vérification d'intégrité (shape, types, valeurs manquantes).
- **Transform** : nettoyage (doublons), typage, renommage en snake_case, création de variables dérivées (`acid_ratio`, `alcohol_density`), contrôles qualité.
- **Load** : export CSV, chargement dans Neon (PostgreSQL) via SQLAlchemy, création d'un index, requêtes SQL d'exploration. Chargement SQLite local en bonus.

## Installation

```bash
git clone https://github.com/<votre-utilisateur>/wine_etl.git
cd wine_etl
pip install -e .
```

## Configuration de la connexion Neon

1. Créez un compte sur [neon.tech](https://neon.tech) et un projet.
2. Récupérez la chaîne de connexion PostgreSQL (format `postgresql://user:password@host/dbname?sslmode=require`).
3. Copiez `.env.example` en `.env` et renseignez `NEON_DATABASE_URL` avec votre vraie chaîne.
4. Ne commitez jamais le fichier `.env` (il est ignoré par `.gitignore`).

## Utilisation en CLI

```bash
# Pipeline complet (Extract + Transform + Load CSV + Load Neon)
wine-etl

# Sans chargement Neon (test hors-ligne)
wine-etl --skip-neon

# Avec chargement SQLite en plus (bonus)
wine-etl --sqlite
```

## Utilisation en Python

```python
from wine_etl.extract import extract_all
from wine_etl.transform import transform_all
from wine_etl.load import export_csv, load_to_neon, run_exploration_queries

wine_df, wq_df = extract_all()
wine_clean, wq_clean = transform_all(wine_df, wq_df)
export_csv(wine_clean, wq_clean)

engine = load_to_neon(wine_clean, wq_clean)
run_exploration_queries(engine)
```

## Tests

```bash
pip install -e ".[test]"
pytest
```

Les tests couvrent les transformations (`tests/test_transform.py`) et ne dépendent pas d'une connexion réseau ou base de données.

## Structure du projet

```
wine_etl/
├── src/wine_etl/
│   ├── __init__.py
│   ├── extract.py
│   ├── transform.py
│   ├── load.py
│   └── cli.py
├── tests/
│   └── test_transform.py
├── pyproject.toml
├── README.md
├── .env.example
├── .gitignore
└── LICENSE
```

## Résultats des requêtes d'exploration

Requêtes exécutées directement sur Neon via `run_exploration_queries(engine)`.

### Alcool moyen par niveau de qualité (`wine_quality_red`)

| Qualité | Alcool moyen |
| --- | --- |
| 3 | 9.96 |
| 4 | 10.27 |
| 5 | 9.89 |
| 6 | 10.66 |
| 7 | 11.49 |
| 8 | 12.16 |

On observe une tendance claire : plus la qualité perçue est élevée, plus le taux d'alcool moyen augmente.

### Nombre d'échantillons et alcool moyen par cépage (`wine`)

| Classe (cépage) | Échantillons | Alcool moyen |
| --- | --- | --- |
| 1 | 59 | 13.74 |
| 2 | 71 | 12.28 |
| 3 | 48 | 13.15 |

Le cépage 1 présente le taux d'alcool moyen le plus élevé, suivi du cépage 3, puis du cépage 2.
