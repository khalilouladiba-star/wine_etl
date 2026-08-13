"""Étape LOAD : export CSV, chargement dans Neon (PostgreSQL) et option SQLite locale."""

import os
import sqlite3

import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.engine import Engine


def export_csv(
    wine_df: pd.DataFrame,
    wq_df: pd.DataFrame,
    wine_path: str = "wine_transformed.csv",
    wq_path: str = "wine_quality_red_transformed.csv",
) -> None:
    """Exporte les deux DataFrames transformés en CSV."""
    wine_df.to_csv(wine_path, index=False)
    wq_df.to_csv(wq_path, index=False)
    print(f"Export CSV terminé : {wine_path}, {wq_path}")


def get_neon_engine() -> Engine:
    """Construit un engine SQLAlchemy à partir de la variable d'environnement NEON_DATABASE_URL.

    Nécessite un fichier .env contenant :
        NEON_DATABASE_URL=postgresql://user:password@host/dbname?sslmode=require
    """
    load_dotenv()
    database_url = os.environ.get("NEON_DATABASE_URL")
    if not database_url:
        raise RuntimeError(
            "NEON_DATABASE_URL non définie. Créez un fichier .env avec cette variable "
            "(voir .env.example)."
        )
    return create_engine(database_url)


def load_to_neon(wine_df: pd.DataFrame, wq_df: pd.DataFrame, engine: Engine | None = None) -> Engine:
    """Charge les deux tables transformées dans Neon et crée un index utile."""
    if engine is None:
        engine = get_neon_engine()

    wine_df.to_sql("wine", engine, if_exists="replace", index=False)
    wq_df.to_sql("wine_quality_red", engine, if_exists="replace", index=False)

    with engine.begin() as conn:
        conn.execute(
            text("CREATE INDEX IF NOT EXISTS idx_quality ON wine_quality_red (quality);")
        )

    print("Chargement Neon terminé : tables 'wine' et 'wine_quality_red' créées, index sur 'quality'.")
    return engine


def run_exploration_queries(engine: Engine) -> None:
    """Exécute deux requêtes SQL d'exploration sur Neon et affiche les résultats."""
    with engine.connect() as conn:
        print("Alcool moyen par niveau de qualité :")
        result = conn.execute(
            text(
                "SELECT quality, AVG(alcohol) AS avg_alcohol "
                "FROM wine_quality_red GROUP BY quality ORDER BY quality;"
            )
        )
        for row in result:
            print(row)

        print("\nNombre d'échantillons et alcool moyen par cépage :")
        result2 = conn.execute(
            text(
                "SELECT class, COUNT(*) AS n, AVG(alcohol) AS avg_alcohol "
                "FROM wine GROUP BY class ORDER BY class;"
            )
        )
        for row in result2:
            print(row)


def load_to_sqlite(wine_df: pd.DataFrame, wq_df: pd.DataFrame, db_path: str = "wine_etl.db") -> None:
    """Chargement optionnel (bonus) dans une base SQLite locale."""
    conn = sqlite3.connect(db_path)
    wine_df.to_sql("wine", conn, if_exists="replace", index=False)
    wq_df.to_sql("wine_quality_red", conn, if_exists="replace", index=False)
    conn.execute("CREATE INDEX IF NOT EXISTS idx_quality ON wine_quality_red(quality);")
    conn.close()
    print(f"Chargement SQLite terminé : {db_path}")
