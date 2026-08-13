"""Interface en ligne de commande (CLI) du pipeline ETL wine_etl."""

import argparse

from wine_etl.extract import extract_all
from wine_etl.transform import transform_all
from wine_etl.load import export_csv, load_to_neon, load_to_sqlite, run_exploration_queries


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Pipeline ETL pour les datasets UCI Wine et Wine Quality (red)."
    )
    parser.add_argument(
        "--skip-neon",
        action="store_true",
        help="N'exécute pas le chargement vers Neon (utile pour tester sans base configurée).",
    )
    parser.add_argument(
        "--sqlite",
        action="store_true",
        help="Charge aussi les données dans une base SQLite locale (bonus).",
    )
    args = parser.parse_args()

    print("=== EXTRACT ===")
    wine_df, wq_df = extract_all()

    print("=== TRANSFORM ===")
    wine_clean, wq_clean = transform_all(wine_df, wq_df)
    print("wine :", wine_clean.shape, " | wine_quality_red :", wq_clean.shape)

    print("=== LOAD (CSV) ===")
    export_csv(wine_clean, wq_clean)

    if not args.skip_neon:
        print("=== LOAD (Neon) ===")
        engine = load_to_neon(wine_clean, wq_clean)
        run_exploration_queries(engine)
    else:
        print("Chargement Neon ignoré (--skip-neon).")

    if args.sqlite:
        print("=== LOAD (SQLite, bonus) ===")
        load_to_sqlite(wine_clean, wq_clean)


if __name__ == "__main__":
    main()
