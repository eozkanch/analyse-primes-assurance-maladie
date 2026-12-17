import sys
from pathlib import Path

import pandas as pd
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src import temizle  # noqa: E402

CSV = temizle.PROCESSED / "ge_primler.csv"


@pytest.mark.parametrize("kod, beklenen", [
    ("FRA-300", 300), ("FRA-2500", 2500), ("FRA-0", 0),
    ("FRA_01_E_0300", 300), ("FRA_06_E_2500", 2500), ("FRA_01_K_0000", 0), ("FRA_03_K_0200", 200),
])
def test_franchise_ayristirma(kod, beklenen):
    assert temizle._franchise_tutari(kod) == beklenen


def test_model_eslemeleri_tam():
    assert set(temizle.MODEL_ESKI) == {"TAR-BASE", "TAR-HMO", "TAR-HAM", "TAR-DIV"}
    assert set(temizle.MODEL_YENI) == {"BASE", "PRAXIS", "FLEX", "TEL_DIG"}
    assert temizle.MODEL_ESKI["TAR-BASE"] == temizle.MODEL_YENI["BASE"] == "standart"


def test_yas_sinifi_eski_ve_yeni_kod():
    assert temizle.YAS_SINIFI["AKL-ERW"] == temizle.YAS_SINIFI["AKA_03_ERW"] == "yetiskin"
    assert temizle.YAS_SINIFI["AKL-KIN"] == temizle.YAS_SINIFI["AKA_01_KIN"] == "cocuk"


@pytest.fixture(scope="module")
def df():
    return pd.read_csv(CSV)


def test_sadece_cenevre_ve_tum_yillar(df):
    assert sorted(df.yil.unique()) == list(range(2019, 2028))


def test_mukerrer_ve_eksik_yok(df):
    anahtar = ["yil", "sirket_no", "tarife_id", "yas_alt_grubu", "kaza_dahil", "franchise"]
    assert not df.duplicated(anahtar).any()
    assert not df.isna().any().any()


def test_prim_pozitif_ve_makul(df):
    assert (df.prim_chf_ay > 0).all()
    assert df.prim_chf_ay.max() < 2000


def test_her_sirketin_adi_var(df):
    assert not df.sirket.str.startswith("BAG-").any()


def test_standart_modelde_sirket_basina_tek_tarife(df):
    d = df[(df.model == "standart") & (df.yil == 2027)]
    assert d.groupby("sirket_no").tarife_id.nunique().eq(1).all()


def test_franchise_artinca_prim_dusuyor(df):
    d = df[(df.yil == 2027) & (df.model == "standart") & (df.yas_sinifi == "yetiskin") & df.kaza_dahil]
    p = d.pivot_table(index="sirket_no", columns="franchise", values="prim_chf_ay")
    ort = p.mean()
    assert ort.is_monotonic_decreasing
