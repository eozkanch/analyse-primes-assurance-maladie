"""Grafik etiketleri (Türkçe / Fransızca). Notebook 03'te `t = etiketler.al(LANG)` ile kullanılır.

Yer tutucular: {son} = son prim yılı.
"""

_TR = {
    "sub": "yetişkin, standart model, kaza dahil",
    "sub_kisa": "yetişkin, standart model",
    "leg300": "Franchise 300 CHF", "leg2500": "Franchise 2500 CHF",
    "prim_ay": "Aylık prim (CHF/ay)", "ort_prim_ay": "Ortalama aylık prim (CHF/ay)",
    "franchise": "Franchise (CHF)",
    "c1_title": "Cenevre {son}: şirketlere göre aylık prim ({sub})",
    "c2_t1": "Franchise arttıkça aylık prim",
    "c2_y2": "Yıllık tasarruf (CHF/yıl)", "c2_t2": "300 CHF franchise'a göre yıllık prim tasarrufu",
    "c2_sup": "Franchise etkisi, Cenevre {son} ({sub_kisa})",
    "c3_x": "Yıllık sağlık harcaması (CHF)",
    "c3_y": "300 CHF franchise ile arasındaki yıllık maliyet farkı (CHF)\n(negatif = daha ucuz)",
    "c3_t": "Franchise başabaş analizi, Cenevre {son}: prim + cepten ödeme",
    "c4_t1": "2026 (HMO / aile doktoru / diğer)", "c4_t2": "{son} (praxis / flex / telmed-dijital)",
    "c4_y": "Standart tarifeye göre indirim (%)",
    "c4_sup": "Model farkı: şirket içi indirim (yetişkin, franchise 300)",
    "modeller": {"aile_doktoru": "aile doktoru", "diger": "diğer", "hmo": "HMO", "flex": "flex",
                 "praxis": "praxis", "telmed_dijital": "telmed/\ndijital"},
    "c5_leg": "{son}'de aktif şirketlerin ortalaması", "c5_x": "Prim yılı",
    "c5_t": "Cenevre: yıllara göre aylık prim (yetişkin, standart model, franchise 300)",
    "c6_x": ["Çocuk", "Genç yetişkin\n(19-25)", "Yetişkin\n(26+)"],
    "c6_t": "Yaş sınıfına göre prim, Cenevre {son} (standart model, franchise 300)",
    "c7_t": "Cenevre {son}: şirket × franchise ({sub})",
}

_FR = {
    "sub": "adulte, modèle standard, accidents inclus",
    "sub_kisa": "adulte, modèle standard",
    "leg300": "Franchise 300 CHF", "leg2500": "Franchise 2500 CHF",
    "prim_ay": "Prime mensuelle (CHF/mois)", "ort_prim_ay": "Prime mensuelle moyenne (CHF/mois)",
    "franchise": "Franchise (CHF)",
    "c1_title": "Genève {son} : prime par assureur ({sub})",
    "c2_t1": "Prime mensuelle selon la franchise",
    "c2_y2": "Économie annuelle (CHF/an)", "c2_t2": "Économie annuelle vs franchise 300",
    "c2_sup": "Effet de la franchise, Genève {son} ({sub_kisa})",
    "c3_x": "Frais de santé annuels (CHF)",
    "c3_y": "Écart de coût annuel vs franchise 300 (CHF)\n(négatif = moins cher)",
    "c3_t": "Seuil de rentabilité de la franchise, Genève {son} : prime + quote-part",
    "c4_t1": "2026 (HMO / médecin de famille / autre)", "c4_t2": "{son} (praxis / flex / télémédecine)",
    "c4_y": "Rabais vs tarif standard (%)",
    "c4_sup": "Écart entre modèles : rabais chez le même assureur (adulte, franchise 300)",
    "modeller": {"aile_doktoru": "médecin de\nfamille", "diger": "autre", "hmo": "HMO", "flex": "flex",
                 "praxis": "praxis", "telmed_dijital": "télémédecine/\nnumérique"},
    "c5_leg": "Moyenne des assureurs actifs en {son}", "c5_x": "Année de prime",
    "c5_t": "Genève : évolution de la prime (adulte, modèle standard, franchise 300)",
    "c6_x": ["Enfant", "Jeune adulte\n(19-25)", "Adulte\n(26+)"],
    "c6_t": "Prime par classe d'âge, Genève {son} (standard, franchise 300)",
    "c7_t": "Genève {son} : assureur × franchise ({sub})",
}


class Etiket(dict):
    def __init__(self, d, son):
        super().__init__(d)
        self.son = son

    def f(self, key):
        """Yer tutucuları doldurulmuş metin."""
        return self[key].format(son=self.son, sub=self["sub"], sub_kisa=self["sub_kisa"])


def al(lang: str, son: int) -> Etiket:
    if lang not in ("tr", "fr"):
        raise ValueError("lang 'tr' veya 'fr' olmalı")
    return Etiket(_TR if lang == "tr" else _FR, son)
