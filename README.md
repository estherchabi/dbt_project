# Atelier 1 — Pipeline CI/CD data (dbt + DuckDB + GitHub Actions)

## Contexte

Ce dépôt contient un pipeline dbt connecté à une base DuckDB de démonstration.
Il est **intentionnellement incomplet** : votre mission est de diagnostiquer les manques
et de mettre en place une chaîne CI/CD data fonctionnelle.

## Structure

```
dbt_project/
├── dbt_project.yml          # configuration dbt
├── profiles.yml             # connexion DuckDB locale
├── models/
│   ├── staging/
│   │   └── stg_orders.sql   # modèle de staging (incomplet)
│   └── marts/
│       └── orders_daily.sql  # agrégation journalière
├── tests/                   # à compléter
└── .github/
    └── workflows/
        └── ci.yml           # workflow CI incomplet (à compléter)
```

## Prérequis

- Python 3.11+
- pip

## Installation locale

```bash
pip install dbt-duckdb sqlfluff sqlfluff-templater-dbt
python data/seed_orders.py   # génère la base DuckDB
dbt run --profiles-dir .
dbt test --profiles-dir .
```

## Ce que vous devez faire

Consultez l'énoncé de l'atelier 1 sur la plateforme du cours.
