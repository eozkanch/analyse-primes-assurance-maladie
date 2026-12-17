"""BAG/OFSP prim dosyalarını opendata.swiss (CKAN API) üzerinden indirir.

Kullanım:
    python src/indir.py            # 2019-2027 hepsi  -> data/raw/<yil>/Praemien_CH.csv
    python src/indir.py 2026 2027  # sadece verilen yıllar

Not: Katalogdaki "Prämien_CH.csv" güncel yılı (2027), "Archiv_Praemien_<yil>.zip"
dosyaları önceki yılları içerir. Şirket adları için ayrıca BAG'ın resmi listesi
(data/raw/liste_assureurs_2024-10-01.pdf) kullanılır.
"""
from __future__ import annotations

import io
import re
import sys
import zipfile
from pathlib import Path

import requests

API = "https://ckan.opendata.swiss/api/3/action/package_show?id=health-insurance-premiums"
RAW = Path(__file__).resolve().parents[1] / "data" / "raw"
HDR = {"User-Agent": "Mozilla/5.0"}  # bagnet.ch varsayılan istemcileri engelliyor


def kaynaklar() -> dict[str, str]:
    r = requests.get(API, headers=HDR, timeout=30)
    r.raise_for_status()
    return {x["display_name"]["en"]: x["download_url"] for x in r.json()["result"]["resources"]}


def indir(yillar: list[int], hedef: Path = RAW) -> None:
    res = kaynaklar()
    guncel = max(yillar) if yillar else None
    for y in sorted(yillar):
        klasor = hedef / str(y)
        klasor.mkdir(parents=True, exist_ok=True)
        cikti = klasor / "Praemien_CH.csv"
        if y == guncel and "Prämien_CH.csv" in res and not _arsivde_var(res, y):
            veri = requests.get(res["Prämien_CH.csv"], headers=HDR, timeout=300).content
        else:
            z = zipfile.ZipFile(io.BytesIO(requests.get(res[f"Archiv_Praemien_{y}.zip"], headers=HDR, timeout=600).content))
            ad = next(n for n in z.namelist() if re.search(r"mien_CH\.csv$", n))
            veri = z.read(ad)
        cikti.write_bytes(veri)
        print(f"{y}: {cikti} ({len(veri) / 1e6:.1f} MB)")


EK_DOSYALAR = {  # katalogdaki ad -> yerel ad
    "Versichertenbestand_CH.csv": "Versichertenbestand_CH.csv",
    "Einzugsgebiete.csv": "Einzugsgebiete.csv",
    "Eingeschr.-Tät.gebiete.csv": "Eingeschr_Taet_gebiete.csv",
}


def ek_dosyalar_indir(hedef: Path = RAW) -> None:
    """Sigortalı sayıları ve kapsama alanı dosyaları (güncel yıl) -> data/raw/2027/."""
    res = kaynaklar()
    klasor = hedef / "2027"
    klasor.mkdir(parents=True, exist_ok=True)
    for ad, yerel in EK_DOSYALAR.items():
        if ad in res:
            yol = klasor / yerel
            yol.write_bytes(requests.get(res[ad], headers=HDR, timeout=120).content)
            print(f"ek dosya: {yol}")


def _arsivde_var(res: dict[str, str], yil: int) -> bool:
    return f"Archiv_Praemien_{yil}.zip" in res


if __name__ == "__main__":
    yillar = [int(a) for a in sys.argv[1:]] or list(range(2019, 2028))
    indir(yillar)
    ek_dosyalar_indir()
