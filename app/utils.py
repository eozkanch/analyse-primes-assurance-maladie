"""Panel yardımcıları: veri okuma, metinler (FR/TR), franchise hesapları."""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd
import streamlit as st

VERI = Path(__file__).resolve().parents[1] / "data" / "processed" / "ge_primler.csv"
KOLONLAR = ["yil", "sirket", "yas_sinifi", "kaza_dahil", "franchise", "model", "model_siniflamasi",
            "tarife_adi", "yas_alt_grubu", "prim_chf_ay"]
VERI_GUNCELLEME = "2026-09-29"  # opendata.swiss kaydındaki 'modified' tarihi (BAG)


@st.cache_data
def veri_yukle() -> pd.DataFrame:
    df = pd.read_csv(VERI, usecols=KOLONLAR)
    # Çocuk: yalnızca K1 (indirimsiz prim); K3/K4/K5 kardeş indirimli primlerdir
    return df[(df.yas_sinifi != "cocuk") | (df.yas_alt_grubu == "K1")].drop(columns="yas_alt_grubu")


def katilim_tavani(yas_sinifi: str) -> int:
    """Yıllık katılım payı tavanı (BAG): yetişkin 700 CHF, çocuk 350 CHF."""
    return 350 if yas_sinifi == "cocuk" else 700


def yillik_maliyet(c, prim_ay: float, franchise: float, tavan: int):
    """Yıllık toplam maliyet = 12 x prim + franchise + %10 katılım payı (tavanlı)."""
    c = np.asarray(c, dtype=float)
    return 12 * prim_ay + np.minimum(c, franchise) + np.minimum(0.10 * np.maximum(c - franchise, 0), tavan)


def basabas(prim1: float, f1: float, prim2: float, f2: float, tavan: int):
    """f1 < f2 için: hangi yıllık harcamada iki seçenek eşitlenir? (yoksa None)."""
    c = np.arange(0, 20001, 10)
    fark = yillik_maliyet(c, prim2, f2, tavan) - yillik_maliyet(c, prim1, f1, tavan)  # >0: yüksek franchise daha pahalı
    idx = np.where(fark >= 0)[0]
    return int(c[idx[0]]) if len(idx) and fark[0] < 0 else None


YAS = {"yetiskin": ("Adulte (26+)", "Yetişkin (26+)"),
       "genc_yetiskin": ("Jeune adulte (19-25)", "Genç yetişkin (19-25)"),
       "cocuk": ("Enfant (0-18)", "Çocuk (0-18)")}
MODEL = {"standart": ("Standard", "Standart"), "hmo": ("HMO", "HMO"),
         "aile_doktoru": ("Médecin de famille", "Aile doktoru"), "diger": ("Autre (≤2026)", "Diğer (≤2026)"),
         "praxis": ("Praxis (HMO/médecin de famille/réseau)", "Praxis (HMO/aile doktoru/ağ)"),
         "flex": ("Flex", "Flex"), "telmed_dijital": ("Télémédecine / numérique", "Telmed / dijital")}

T = {
    "fr": {
        "lang": "Langue", "title": "Primes de l'assurance-maladie de base à Genève",
        "intro": "Comparez les **primes de catalogue** LAMal du canton de Genève (2019–2027) par assureur, franchise, modèle et classe d'âge.",
        "filters": "Filtres", "year": "Année de prime", "age": "Classe d'âge", "accident": "Couverture accidents",
        "acc_yes": "Incluse", "acc_no": "Exclue", "franchise": "Franchise (CHF)", "model": "Modèle", "insurers": "Assureurs",
        "no_data": "Aucune donnée pour ces filtres. Élargissez la sélection.",
        "model_note_old": "Classification 2019–2026 : standard, HMO, médecin de famille, autre.",
        "model_note_new": "Classification 2027 : standard, praxis, flex, télémédecine/numérique (l'OFSP a changé les catégories ; "
                          "2027 et les années précédentes ne sont comparables qu'approximativement).",
        "cheapest": "Offre la moins chère", "average": "Prime moyenne", "priciest": "Offre la plus chère", "per_month": "CHF/mois",
        "offers": "{n} offres", "table": "Offres (de la moins chère à la plus chère)", "download": "Télécharger en CSV",
        "col_insurer": "Assureur", "col_tariff": "Tarif", "col_model": "Modèle", "col_premium": "Prime (CHF/mois)",
        "chart_insurer": "Prime par assureur (offre la moins chère de chacun)", "chart_trend": "Évolution annuelle (moyenne et fourchette)",
        "chart_fr": "Effet de la franchise (prime moyenne)", "mean": "Moyenne", "range": "Min–max",
        "x_year": "Année de prime", "y_premium": "Prime mensuelle (CHF/mois)", "x_fr": "Franchise (CHF)",
        "calc": "Calculateur d'économie sur la franchise", "from": "Franchise actuelle", "to": "Franchise comparée",
        "calc_need": "Il faut au moins deux franchises dans la sélection.",
        "calc_nodata": "Prime moyenne introuvable pour l'une des franchises avec ces filtres.",
        "saving": "Économie annuelle de prime", "extra_risk": "Risque supplémentaire maximal",
        "breakeven": "Seuil de rentabilité (frais de santé/an)",
        "be_text": "En dessous d'environ **{c} CHF** de frais annuels, la franchise {hi} CHF coûte moins cher ; au-dessus, la franchise {lo} CHF.",
        "be_none": "Pas de seuil dans la plage 0–20 000 CHF avec ces primes (une option est toujours moins chère).",
        "assump": "Hypothèses : quote-part de 10 % au-delà de la franchise, plafonnée à {cap} CHF/an (source : OFSP). Primes moyennes de la sélection.",
        "warn_title": "Avertissement",
        "disclaimer": "Ce tableau de bord est une analyse de données ; il ne constitue ni un conseil en assurance ni un outil de comparaison officiel. "
                      "Pour les primes actuelles, consultez priminfo.admin.ch.",
        "source": "Source : OFSP/BAG, « Primes de l'assurance-maladie », opendata.swiss. Le champ de licence est vide dans la fiche du jeu de données : "
                  "vérifiez les conditions d'utilisation avant toute réutilisation. Noms des assureurs : liste OFSP.",
        "coverage": "Données : années {y0}–{y1} · mise à jour de la source OFSP : {upd} · primes de catalogue, sans subsides ni assurances complémentaires.",
    },
    "tr": {
        "lang": "Dil", "title": "Cenevre'de temel sağlık sigortası primleri",
        "intro": "Cenevre kantonunun LAMal **liste primlerini** (2019–2027) şirket, franchise, model ve yaş sınıfına göre karşılaştırın.",
        "filters": "Filtreler", "year": "Prim yılı", "age": "Yaş sınıfı", "accident": "Kaza kapsamı",
        "acc_yes": "Dahil", "acc_no": "Hariç", "franchise": "Franchise (CHF)", "model": "Model", "insurers": "Şirketler",
        "no_data": "Bu filtrelerle veri yok. Seçimi genişletin.",
        "model_note_old": "2019–2026 sınıflandırması: standart, HMO, aile doktoru, diğer.",
        "model_note_new": "2027 sınıflandırması: standart, praxis, flex, telmed/dijital (BAG kategorileri değiştirdi; "
                          "2027 ile önceki yıllar yalnızca yaklaşık karşılaştırılabilir).",
        "cheapest": "En ucuz teklif", "average": "Ortalama prim", "priciest": "En pahalı teklif", "per_month": "CHF/ay",
        "offers": "{n} teklif", "table": "Teklifler (ucuzdan pahalıya)", "download": "CSV olarak indir",
        "col_insurer": "Şirket", "col_tariff": "Tarife", "col_model": "Model", "col_premium": "Prim (CHF/ay)",
        "chart_insurer": "Şirketlere göre prim (her şirketin en ucuz teklifi)", "chart_trend": "Yıllara göre trend (ortalama ve aralık)",
        "chart_fr": "Franchise etkisi (ortalama prim)", "mean": "Ortalama", "range": "Min–maks",
        "x_year": "Prim yılı", "y_premium": "Aylık prim (CHF/ay)", "x_fr": "Franchise (CHF)",
        "calc": "Franchise tasarruf hesaplayıcı", "from": "Mevcut franchise", "to": "Karşılaştırılan franchise",
        "calc_need": "Seçimde en az iki franchise olmalı.",
        "calc_nodata": "Bu filtrelerle franchise'lardan birinin ortalama primi bulunamadı.",
        "saving": "Yıllık prim tasarrufu", "extra_risk": "En fazla ek risk",
        "breakeven": "Başabaş (yıllık sağlık harcaması)",
        "be_text": "Yıllık harcama yaklaşık **{c} CHF**'nin altındaysa {hi} CHF franchise, üstündeyse {lo} CHF franchise daha ucuz.",
        "be_none": "Bu primlerle 0–20.000 CHF aralığında başabaş yok (bir seçenek her zaman daha ucuz).",
        "assump": "Varsayımlar: franchise üstünde %10 katılım payı, yıllık en fazla {cap} CHF (kaynak: BAG). Seçimin ortalama primleri.",
        "warn_title": "Uyarı",
        "disclaimer": "Bu panel bir veri analizi çalışmasıdır, sigorta tavsiyesi veya resmi karşılaştırma aracı değildir. "
                      "Güncel primler için priminfo.admin.ch'e bakın.",
        "source": "Kaynak: BAG/OFSP, « Krankenversicherungsprämien », opendata.swiss. Veri seti kaydında lisans alanı boş: "
                  "yeniden kullanmadan önce kullanım koşullarını kontrol edin. Şirket adları: BAG listesi.",
        "coverage": "Veri: {y0}–{y1} yılları · BAG kaynağının son güncellemesi: {upd} · liste primleri; prim indirimi ve tamamlayıcı sigorta yok.",
    },
}
