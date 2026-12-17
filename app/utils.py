"""Panel yardımcıları: veri okuma, metinler (FR/TR), franchise hesapları."""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd
import streamlit as st

VERI = Path(__file__).resolve().parents[1] / "data" / "processed" / "ge_primler.csv"
KOLONLAR = ["yil", "sirket", "yas_sinifi", "kaza_dahil", "franchise", "model", "model_siniflamasi",
            "tarife_adi", "yas_alt_grubu", "prim_chf_ay", "pay_ge_yuzde"]
VERI_GUNCELLEME = "2026-09-29"  # opendata.swiss kaydındaki 'modified' tarihi (BAG)


@st.cache_data
def _oku(yol: str, degisim: float, kolonlar: tuple) -> pd.DataFrame:
    """Önbellek anahtarı = dosya yolu + değişim zamanı + sütunlar: veri veya sütun listesi değişince eski önbellek kullanılmaz."""
    df = pd.read_csv(yol, usecols=list(kolonlar))
    # Çocuk: yalnızca K1 (indirimsiz prim); K3/K4/K5 kardeş indirimli primlerdir
    return df[(df.yas_sinifi != "cocuk") | (df.yas_alt_grubu == "K1")].drop(columns="yas_alt_grubu")


def veri_yukle() -> pd.DataFrame:
    return _oku(str(VERI), VERI.stat().st_mtime, tuple(KOLONLAR))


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
        "chart_insurer": "Prime par assureur (offre la moins chère de chacun)", "chart_trend": "Évolution annuelle du modèle standard (moyenne et fourchette)",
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
        "chart_insurer": "Şirketlere göre prim (her şirketin en ucuz teklifi)", "chart_trend": "Standart modelin yıllık trendi (ortalama ve aralık)",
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


# ---- UX rehberi (UX_STREAMLIT.md) ile eklenen metinler ve yardımcılar
GITHUB = "https://github.com/eozkanch/analyse-primes-assurance-maladie"
ACCENT, NEUTRAL = "#C8102E", "#5B7C99"  # tek vurgu rengi + nötr ton


def pay_metni(p: float, lang: str) -> str:
    """Pazar payı metni; çok küçük paylar '<0.1' diye gösterilir."""
    s = "< 0.1" if p < 0.05 else f"{p:.1f}"
    return f"{s} %" if lang == "fr" else f"%{s}".replace("%< ", "<%")


def chf(x: float, ondalik: int = 0) -> str:
    """İsviçre biçimi: 1'234 veya 1'234.5"""
    return f"{x:,.{ondalik}f}".replace(",", "'")


TX = {
    "fr": {
        "tagline": "Primes LAMal à Genève : comparaison par assureur, franchise et modèle.",
        "tab_overview": "Vue d'ensemble", "tab_insurers": "Assureurs", "tab_trend": "Évolution",
        "tab_franchise": "Franchise & calculateur", "tab_method": "Méthode & à propos",
        "reset": "Réinitialiser les filtres",
        "help_age": "Adulte : 26 ans et plus. Jeune adulte : 19–25 ans. Enfant : jusqu'à 18 ans (prime « K1 », sans rabais fratrie).",
        "help_acc": "Avec ou sans couverture des accidents dans l'assurance de base.",
        "help_fr": "Franchise : montant annuel que vous payez vous-même avant que l'assurance rembourse. Plus elle est haute, plus la prime est basse. "
                   "Adultes : 300–2500 CHF ; enfants : 0–600 CHF.",
        "help_model": "Standard : libre choix du médecin. Praxis/HMO/médecin de famille : premier recours imposé. Télémédecine : appel avant consultation. "
                      "Flex : modèles flexibles. Les catégories ont changé en 2027.",
        "help_insurers": "Décochez des assureurs pour les exclure de tous les graphiques.",
        "legend_cheapest": "Offre la moins chère", "legend_others": "Autres offres",
        "hover_premium": "CHF/mois",
        "c_insurer": "Entre l'offre la moins chère et la plus chère de cette sélection : **{d} CHF/mois** (≈ {y} CHF/an).",
        "c_trend": "Prime moyenne : **{a} CHF** en {y0} → **{b} CHF** en {y1} (**{p:+.1f} %**).",
        "c_franchise": "Passer de la franchise {lo} à {hi} CHF baisse la prime moyenne de **{p:.0f} %** ({d} CHF/mois).",
        "heat_title": "Prime la plus basse par assureur et franchise (CHF/mois)",
        "heat_none": "Pas assez de franchises dans la sélection pour une carte thermique.",
        "spend": "Frais de santé annuels estimés (CHF)",
        "spend_help": "Total que vous pensez dépenser en soins remboursables sur une année (hors primes).",
        "tbl_cost": "Coût annuel estimé selon la franchise",
        "col_fr": "Franchise", "col_prem_y": "Primes / an", "col_oop": "À payer de sa poche", "col_total": "Total estimé",
        "best": "Pour {s} CHF de frais par an, la franchise la plus avantageuse est **{f} CHF** (total estimé : {t} CHF/an).",
        "estimate": "Estimation indicative, pas une prévision.",
        "method_title": "Méthode, limites et données",
        "method_md": (
            "- **Données :** primes de catalogue de l'assurance de base (LAMal) du canton de Genève, publiées par l'OFSP, années de prime 2019–2027.\n"
            "- **Sélection :** les chiffres suivent les filtres de la barre latérale. Pour les enfants, seule la prime sans rabais (K1) est utilisée.\n"
            "- **Franchise et quote-part :** après la franchise, 10 % des frais restent à votre charge, au maximum 700 CHF/an (adulte) ou 350 CHF/an (enfant).\n"
            "- **Classification des modèles :** l'OFSP a changé les catégories en 2027 (HMO/médecin de famille/autre → praxis/flex/télémédecine) ; "
            "les comparaisons entre 2027 et les années précédentes sont approximatives.\n"
            "- **Limites :** uniquement des primes de catalogue ; ni état de santé personnel, ni subsides, ni assurances complémentaires, ni qualité des prestations.\n"
            "- **Pas de collecte de données personnelles** dans ce tableau de bord."),
        "about_title": "À propos",
        "about_md": "Projet d'analyse de données ouvert. Code, notebooks et méthode : [GitHub]({gh}). Auteur : [eozkanch](https://github.com/eozkanch).",
        "trend_note": "Seul le modèle standard est comparable sur toutes les années (l'OFSP a changé les catégories alternatives en 2027). Franchise et assureurs : selon vos filtres.",
        "col_share": "Part de marché (%)",
        "share_of": "part de marché : {p}",
        "c_market": "Les 4 plus gros assureurs de la sélection regroupent **{s:.0f} %** des assurés genevois ; entre eux, l'écart entre leurs offres les moins chères est de **{d} CHF/mois** (≈ {y} CHF/an). "
                    "Les assureurs sous 1 % de part de marché ne regroupent que {sm:.1f} % des assurés : les offres les plus chères concernent donc très peu de monde.",
        "share_note": "Part de marché = assurés moyens à Genève en 2025 (OFSP) ; disponible seulement pour les assureurs encore actifs.",
        "first_load": "Le premier chargement peut prendre quelques secondes (hébergement gratuit).",
    },
    "tr": {
        "tagline": "Cenevre'de LAMal primleri: şirket, franchise ve modele göre karşılaştırma.",
        "tab_overview": "Genel görünüm", "tab_insurers": "Şirketler", "tab_trend": "Yıllık trend",
        "tab_franchise": "Franchise ve hesaplayıcı", "tab_method": "Yöntem ve hakkında",
        "reset": "Filtreleri sıfırla",
        "help_age": "Yetişkin: 26 yaş ve üzeri. Genç yetişkin: 19–25 yaş. Çocuk: 18 yaşına kadar (kardeş indirimi olmayan \"K1\" primi).",
        "help_acc": "Temel sigortada kaza kapsamı dahil mi, hariç mi.",
        "help_fr": "Franchise: sigorta ödemeye başlamadan önce yıllık olarak kendi cebinizden ödediğiniz tutar. Ne kadar yüksekse prim o kadar düşük. "
                   "Yetişkin: 300–2500 CHF; çocuk: 0–600 CHF.",
        "help_model": "Standart: serbest doktor seçimi. Praxis/HMO/aile doktoru: önce belirli doktora gidilir. Telmed: muayeneden önce telefon. "
                      "Flex: esnek modeller. Kategoriler 2027'de değişti.",
        "help_insurers": "Bir şirketin işaretini kaldırırsanız tüm grafiklerden çıkar.",
        "legend_cheapest": "En ucuz teklif", "legend_others": "Diğer teklifler",
        "hover_premium": "CHF/ay",
        "c_insurer": "Bu seçimde en ucuz ile en pahalı teklif arasındaki fark: **{d} CHF/ay** (≈ {y} CHF/yıl).",
        "c_trend": "Ortalama prim: {y0}'de **{a} CHF** → {y1}'de **{b} CHF** (**{p:+.1f} %**).",
        "c_franchise": "Franchise'ı {lo}'dan {hi} CHF'ye çıkarmak ortalama primi **%{p:.0f}** düşürür ({d} CHF/ay).",
        "heat_title": "Şirket ve franchise'a göre en düşük prim (CHF/ay)",
        "heat_none": "Isı haritası için seçimde yeterli franchise yok.",
        "spend": "Tahmini yıllık sağlık harcaması (CHF)",
        "spend_help": "Bir yılda geri ödenebilir sağlık hizmetlerine harcayacağınızı düşündüğünüz toplam tutar (primler hariç).",
        "tbl_cost": "Franchise'a göre tahmini yıllık maliyet",
        "col_fr": "Franchise", "col_prem_y": "Prim / yıl", "col_oop": "Cepten ödeme", "col_total": "Tahmini toplam",
        "best": "Yıllık {s} CHF harcamada en avantajlı franchise **{f} CHF** (tahmini toplam: {t} CHF/yıl).",
        "estimate": "Tahmindir, öngörü değildir.",
        "method_title": "Yöntem, sınırlamalar ve veri",
        "method_md": (
            "- **Veri:** BAG/OFSP'nin yayımladığı Cenevre kantonu temel sigorta (LAMal) liste primleri, 2019–2027 prim yılları.\n"
            "- **Seçim:** rakamlar kenar çubuğundaki filtrelere göre değişir. Çocuklar için yalnızca indirimsiz prim (K1) kullanılır.\n"
            "- **Franchise ve katılım payı:** franchise'tan sonra masrafın %10'u sizde kalır; yıllık en fazla 700 CHF (yetişkin) veya 350 CHF (çocuk).\n"
            "- **Model sınıflandırması:** BAG kategorileri 2027'de değiştirdi (HMO/aile doktoru/diğer → praxis/flex/telmed); "
            "2027 ile önceki yılların karşılaştırması yaklaşıktır.\n"
            "- **Sınırlamalar:** yalnızca liste primleri; kişisel sağlık durumu, prim indirimi (sübvansiyon), tamamlayıcı sigorta ve hizmet kalitesi yok.\n"
            "- **Bu panel kişisel veri toplamaz.**"),
        "about_title": "Hakkında",
        "about_md": "Açık bir veri analizi projesi. Kod, notebook'lar ve yöntem: [GitHub]({gh}). Yazar: [eozkanch](https://github.com/eozkanch).",
        "trend_note": "Yalnızca standart model tüm yıllarda karşılaştırılabilir (BAG alternatif model kategorilerini 2027'de değiştirdi). Franchise ve şirketler: filtrelerinize göre.",
        "col_share": "Pazar payı (%)",
        "share_of": "pazar payı: {p}",
        "c_market": "Seçimdeki en büyük 4 şirket Cenevre sigortalılarının **%{s:.0f}**'ini kapsıyor; en ucuz teklifleri arasındaki fark **{d} CHF/ay** (≈ {y} CHF/yıl). "
                    "Pazar payı %1'in altındaki şirketler sigortalıların yalnızca %{sm:.1f}'ini kapsıyor: en pahalı teklifler çok az kişiyi ilgilendiriyor.",
        "share_note": "Pazar payı = Cenevre'deki 2025 ortalama sigortalı sayısı (BAG); yalnızca hâlâ faaliyette olan şirketler için vardır.",
        "first_load": "İlk açılış birkaç saniye sürebilir (ücretsiz barındırma).",
    },
}
for _l in T:
    T[_l].update(TX[_l])
