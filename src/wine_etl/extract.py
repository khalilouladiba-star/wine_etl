"""Étape EXTRACT : téléchargement et chargement des datasets UCI Wine et Wine Quality (red)."""

import pandas as pd

WINE_URL = "https://archive.ics.uci.edu/ml/machine-learning-databases/wine/wine.data"
WINE_QUALITY_URL = (
    "https://archive.ics.uci.edu/ml/machine-learning-databases/wine-quality/winequality-red.csv"
)

WINE_COLUMNS = [
    "class",
    "alcohol",
    "malic_acid",
    "ash",
    "alcalinity_of_ash",
    "magnesium",
    "total_phenols",
    "flavanoids",
    "nonflavanoid_phenols",
    "proanthocyanins",
    "color_intensity",
    "hue",
    "od280_od315_of_diluted_wines",
    "proline",
]


def extract_wine(url: str = WINE_URL) -> pd.DataFrame:
    """Télécharge et charge le dataset Wine (sans en-têtes dans le fichier source)."""
    df = pd.read_csv(url, header=None, names=WINE_COLUMNS)
    return df


def extract_wine_quality(url: str = WINE_QUALITY_URL) -> pd.DataFrame:
    """Télécharge et charge le dataset Wine Quality (red), séparateur ';'."""
    df = pd.read_csv(url, sep=";")
    return df


def check_integrity(df: pd.DataFrame, name: str) -> None:
    """Affiche un résumé de contrôle : shape, dtypes, valeurs manquantes."""
    print(f"--- Contrôle d'intégrité : {name} ---")
    print("Shape :", df.shape)
    print("Types :\n", df.dtypes)
    print("Valeurs manquantes par colonne :\n", df.isna().sum())
    print()


def extract_all() -> tuple[pd.DataFrame, pd.DataFrame]:
    """Extrait les deux datasets et affiche les contrôles d'intégrité."""
    wine_df = extract_wine()
    wq_df = extract_wine_quality()

    check_integrity(wine_df, "wine")
    check_integrity(wq_df, "wine_quality_red")

    return wine_df, wq_df
