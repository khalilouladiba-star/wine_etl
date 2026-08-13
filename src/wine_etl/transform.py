"""Étape TRANSFORM : nettoyage, typage, renommage et création de variables dérivées."""

import pandas as pd


def transform_wine(df: pd.DataFrame) -> pd.DataFrame:
    """Nettoie et transforme le dataset Wine.

    - Suppression des doublons
    - Imputation des valeurs manquantes (médiane) pour alcohol et malic_acid
    - Typage de la colonne class en category
    - Contrôle qualité : pas de valeurs négatives pour alcohol
    """
    df = df.drop_duplicates().copy()

    for col in ["alcohol", "malic_acid"]:
        if df[col].isna().any():
            df[col] = df[col].fillna(df[col].median())

    df["class"] = df["class"].astype("category")

    assert (df["alcohol"] >= 0).all(), "Valeurs négatives détectées dans alcohol"

    return df


def transform_wine_quality(df: pd.DataFrame) -> pd.DataFrame:
    """Nettoie et transforme le dataset Wine Quality (red).

    - Suppression des doublons
    - Renommage en snake_case (déjà le cas ici, conservé pour cohérence)
    - Création de 2 variables dérivées : acid_ratio, alcohol_density
    - Contrôle qualité : pas de valeurs négatives pour alcohol
    """
    df = df.drop_duplicates().copy()

    rename_map = {
        "fixed acidity": "fixed_acidity",
        "volatile acidity": "volatile_acidity",
        "citric acid": "citric_acid",
        "residual sugar": "residual_sugar",
        "free sulfur dioxide": "free_sulfur_dioxide",
        "total sulfur dioxide": "total_sulfur_dioxide",
    }
    df = df.rename(columns=rename_map)
    df.columns = [c.replace(" ", "_") for c in df.columns]

    df["acid_ratio"] = df["fixed_acidity"] / (df["volatile_acidity"] + 1e-6)
    df["alcohol_density"] = df["alcohol"] / df["density"]

    assert (df["alcohol"] >= 0).all(), "Valeurs négatives détectées dans alcohol"

    return df


def transform_all(wine_df: pd.DataFrame, wq_df: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Applique les transformations aux deux datasets."""
    wine_clean = transform_wine(wine_df)
    wq_clean = transform_wine_quality(wq_df)
    return wine_clean, wq_clean
