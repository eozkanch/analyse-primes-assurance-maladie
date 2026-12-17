"""Cenevre (GE) sağlık sigortası prim verisini temizleyen yardımcı fonksiyonlar.

Kaynak: BAG/OFSP "Prämien_CH" dosyaları (her yıl için ayrı, formatları farklı).
Kullanım:  python src/temizle.py   ->  data/processed/ge_primler.csv
"""
from __future__ import annotations

import re
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
PROCESSED = ROOT / "data" / "processed"
YILLAR = list(range(2019, 2028))  # Geschäftsjahr = prim yılı

YAS_SINIFI = {
    "AKL-ERW": "yetiskin", "AKA_03_ERW": "yetiskin",
    "AKL-JUG": "genc_yetiskin", "AKA_02_JUG": "genc_yetiskin",
    "AKL-KIN": "cocuk", "AKA_01_KIN": "cocuk",
}
# 2019-2026 sınıflandırması (BASE / HMO / HAM / DIV)
MODEL_ESKI = {
    "TAR-BASE": "standart", "TAR-HMO": "hmo",
    "TAR-HAM": "aile_doktoru", "TAR-DIV": "diger",
}
# 2027'de BAG model tiplerini yeniden tanımladı (BASE / PRAXIS / FLEX / TEL_DIG)
MODEL_YENI = {
    "BASE": "standart", "PRAXIS": "praxis", "FLEX": "flex", "TEL_DIG": "telmed_dijital",
}


def _oku(yil: int) -> pd.DataFrame:
    """Bir yılın ham CSV'sini okur; ayraç ve kodlama yıldan yıla değişiyor."""
    yol = RAW / str(yil) / "Praemien_CH.csv"
    ornek = yol.read_bytes()[:4000]
    try:
        ornek.decode("utf-8")
        kodlama = "utf-8-sig"
    except UnicodeDecodeError:
        kodlama = "latin-1"
    ayrac = ";" if ornek.count(b";") > ornek.count(b",") else ","
    return pd.read_csv(yol, sep=ayrac, encoding=kodlama, dtype=str)


def _franchise_tutari(kod: str) -> int:
    """'FRA-300' -> 300 ; 'FRA_01_E_0300' -> 300."""
    return int(re.findall(r"\d+", kod)[-1])


def temizle_yil(yil: int, kanton: str = "GE") -> pd.DataFrame:
    d = _oku(yil)
    d = d[d["Kanton"] == kanton].copy()
    yeni_format = d["Tariftyp"].isin(MODEL_YENI)

    out = pd.DataFrame({
        "yil": d["Geschäftsjahr"].astype(int),
        "sirket_no": d["Versicherer"].astype(int),
        "yas_sinifi": d["Altersklasse"].map(YAS_SINIFI),
        "yas_alt_grubu": d["Altersuntergruppe"].fillna(d["Altersklasse"].str[-3:].map({"ERW": "E1", "JUG": "J1"})),
        "kaza_dahil": d["Unfalleinschluss"].str.startswith("MIT"),
        "tarife_id": d["Tarif"],
        "tarife_adi": d["Tarifbezeichnung"],
        "model": d["Tariftyp"].map({**MODEL_ESKI, **MODEL_YENI}),
        "model_siniflamasi": yeni_format.map({True: "2027+", False: "2019-2026"}),
        "franchise": d["Franchise"].map(_franchise_tutari),
        "prim_chf_ay": d["Prämie"].astype(float),
        "ordinary_franchise": d["isBaseF"].astype(int).astype(bool),
    })
    out["standart_model"] = out["model"].eq("standart")
    return out


LISTELER = ["liste_assureurs_2024-10-01.pdf", "liste_assureurs_2021-01-01.pdf"]  # yeniden eskiye


def _listeden_oku(pdf: Path) -> pd.DataFrame:
    from pypdf import PdfReader

    metin = "\n".join(p.extract_text() for p in PdfReader(pdf).pages[:3])
    satirlar = re.findall(r"^(\d+) (?:x )?(.+?) \d{4} .+$", metin, flags=re.M)
    return pd.DataFrame(satirlar, columns=["sirket_no", "sirket"]).astype({"sirket_no": int})


def sirket_adlari() -> pd.DataFrame:
    """BAG'ın resmi listelerinden (PDF) BAG numarası -> şirket adı.

    Önce 2024 listesi, bulunamayanlar için 2021 listesi (artık çekilmiş/birleşmiş şirketler).
    """
    tum = pd.concat([_listeden_oku(RAW / ad) for ad in LISTELER], ignore_index=True)
    tum["sirket"] = tum["sirket"].str.strip()
    return tum.drop_duplicates("sirket_no", keep="first")


def sigortali_sayilari(kanton: str = "GE") -> pd.DataFrame:
    """BAG Versichertenbestand_CH: şirket başına ortalama sigortalı sayısı (2025) ve kanton içi pay (%).

    Dosya yalnızca güncel dönemi içerir; 2019-2023'te çekilen şirketler için değer yoktur (NaN).
    """
    vb = pd.read_csv(RAW / "2027" / "Versichertenbestand_CH.csv", encoding="utf-8-sig")
    vb = vb[vb["Kanton"] == kanton].rename(columns={"Versicherer": "sirket_no", "Durchschnittsbestand": "sigortali_ge"})
    vb["pay_ge_yuzde"] = vb["sigortali_ge"] / vb["sigortali_ge"].sum() * 100
    return vb[["sirket_no", "sigortali_ge", "pay_ge_yuzde"]]


def hepsini_olustur() -> pd.DataFrame:
    df = pd.concat([temizle_yil(y) for y in YILLAR], ignore_index=True)
    adlar = sirket_adlari()
    df = df.merge(adlar, on="sirket_no", how="left")
    df = df.merge(sigortali_sayilari(), on="sirket_no", how="left")
    df["sirket"] = df["sirket"].fillna("BAG-" + df["sirket_no"].astype(str))
    return df


if __name__ == "__main__":
    PROCESSED.mkdir(parents=True, exist_ok=True)
    veri = hepsini_olustur()
    veri.to_csv(PROCESSED / "ge_primler.csv", index=False)
    print(veri.shape)
    print(veri.groupby("yil").size())
