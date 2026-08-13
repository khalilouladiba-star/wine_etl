"""Tests unitaires pour le module transform (pas de dépendance réseau)."""

import pandas as pd
import pytest

from wine_etl.transform import transform_wine, transform_wine_quality


@pytest.fixture
def sample_wine_df():
    return pd.DataFrame(
        {
            "class": [1, 1, 2],
            "alcohol": [13.2, 13.2, 12.1],
            "malic_acid": [1.5, 1.5, 2.1],
            "ash": [2.4, 2.4, 2.3],
            "alcalinity_of_ash": [15.6, 15.6, 18.0],
            "magnesium": [127, 127, 100],
            "total_phenols": [2.8, 2.8, 2.6],
            "flavanoids": [3.06, 3.06, 2.5],
            "nonflavanoid_phenols": [0.28, 0.28, 0.3],
            "proanthocyanins": [2.29, 2.29, 1.9],
            "color_intensity": [5.64, 5.64, 4.1],
            "hue": [1.04, 1.04, 1.0],
            "od280_od315_of_diluted_wines": [3.92, 3.92, 3.0],
            "proline": [1065, 1065, 800],
        }
    )


@pytest.fixture
def sample_wq_df():
    return pd.DataFrame(
        {
            "fixed acidity": [7.4, 7.8],
            "volatile acidity": [0.7, 0.88],
            "citric acid": [0.0, 0.0],
            "residual sugar": [1.9, 2.6],
            "chlorides": [0.076, 0.098],
            "free sulfur dioxide": [11.0, 25.0],
            "total sulfur dioxide": [34.0, 67.0],
            "density": [0.9978, 0.9968],
            "pH": [3.51, 3.2],
            "sulphates": [0.56, 0.68],
            "alcohol": [9.4, 9.8],
            "quality": [5, 5],
        }
    )


def test_transform_wine_removes_duplicates(sample_wine_df):
    result = transform_wine(sample_wine_df)
    assert result.shape[0] == 2  # une ligne dupliquée supprimée


def test_transform_wine_class_is_category(sample_wine_df):
    result = transform_wine(sample_wine_df)
    assert str(result["class"].dtype) == "category"


def test_transform_wine_quality_creates_derived_columns(sample_wq_df):
    result = transform_wine_quality(sample_wq_df)
    assert "acid_ratio" in result.columns
    assert "alcohol_density" in result.columns


def test_transform_wine_quality_renames_columns(sample_wq_df):
    result = transform_wine_quality(sample_wq_df)
    assert "fixed_acidity" in result.columns
    assert "fixed acidity" not in result.columns


def test_transform_wine_quality_no_negative_alcohol(sample_wq_df):
    result = transform_wine_quality(sample_wq_df)
    assert (result["alcohol"] >= 0).all()
