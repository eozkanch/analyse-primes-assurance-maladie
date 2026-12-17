🇫🇷 **Français** · 🇹🇷 [Türkçe](README.tr.md)

# Primes de l'assurance-maladie de base à Genève (2019–2027)

Analyse de données (Python, pandas, matplotlib/seaborn, Jupyter) comparant les **primes de catalogue** de l'assurance obligatoire des soins (LAMal) dans le canton de Genève (GE)
selon l'assureur, la franchise, le modèle et la classe d'âge, et montrant leur évolution dans le temps.

> **Ce projet est une analyse, pas un conseil financier ou en assurance.**

**🔗 Tableau de bord interactif (FR/TR) : <https://analyse-primes-assurance-maladie.streamlit.app/>**

## Aperçu

| Vue d'ensemble | Assureurs |
|---|---|
| ![Vue d'ensemble](outputs/screenshots/panel_fr_vue_ensemble.png) | ![Assureurs](outputs/screenshots/panel_fr_assureurs.png) |
| ![Franchise et calculateur](outputs/screenshots/panel_fr_franchise.png) | ![Mobile](outputs/screenshots/panel_fr_mobile.png) |

*Hébergement gratuit : le premier chargement peut prendre quelques secondes si l'application était en veille.*

## Questions

1. Quelle est la différence entre les assureurs ?
2. De combien la prime baisse-t-elle quand la franchise augmente, et à partir de quelles dépenses de santé quelle franchise est la plus avantageuse ?
3. Les modèles alternatifs (HMO, médecin de famille, télémédecine) sont-ils vraiment moins chers ?
4. Quelles sont les offres les moins chères et les plus chères ?
5. Comment les primes ont-elles évolué depuis 2019 ?
6. Quelle est la différence entre les classes d'âge ?

Sauf mention contraire : **adulte (26+), couverture accidents incluse, prime mensuelle (CHF/mois), année de prime 2027** (publiée par l'OFSP en septembre 2026).

## Principaux résultats (2027, adulte, accidents inclus)

1. **L'écart entre assureurs est important.** Modèle standard, franchise 300 CHF : l'assureur le moins cher demande 711 CHF/mois (Assura-Basis), le plus cher 916 CHF/mois (rhenusana).
   Soit 204 CHF/mois d'écart, **environ 2 450 CHF/an** ; la moyenne est de 778 CHF/mois. Sur les 106 offres (tous modèles), l'écart entre la moins chère et la plus chère est de 304 CHF/mois (3 648 CHF/an).
   **Attention :** les assureurs les plus chers (rhenusana, Agrisano, vita surselva) comptaient en 2025 respectivement 3, 13 et ≈0 assurés à Genève ; cet écart maximal est donc théorique (voir résultat 7).
2. **Passer de la franchise 300 à 2500 CHF fait économiser en moyenne 128 CHF/mois (≈1 540 CHF/an)** (778 → 650 CHF/mois). En contrepartie, la charge maximale à payer de sa poche augmente de 2 200 CHF.
   Avec la règle légale de quote-part (10 %, max. 700 CHF/an), le seuil de rentabilité se situe à **environ 2 000 CHF de frais de santé par an** :
   en dessous, la franchise 2500 CHF est globalement moins chère ; au-dessus, c'est la franchise 300 CHF.
3. **Les modèles alternatifs sont en moyenne 12 à 14 % moins chers** (par rapport au tarif standard du même assureur, franchise 300). En 2027 : praxis (médecin de famille/HMO/réseau) 14,3 %,
   flex 12,1 %, télémédecine/numérique 12,0 % ; en 2026 : HMO 13,7 %, médecin de famille 11,6 %. Cet écart est stable depuis 2019. L'offre la moins chère de toutes
   est « QualiMed » (flex) d'Assura-Basis : 611,7 CHF/mois.
4. **Les primes ont augmenté d'environ 21 % entre 2019 et 2027** (modèle standard, moy. 642 → 778 CHF/mois). Les plus fortes hausses : 2024 (+6,6 %) et 2025 (+5,0 %) ; 2027 : +1,9 %.
   Le nombre d'assureurs est passé de 36 à 21 sur la période (fusions/retraits).
5. **Classe d'âge :** la prime des jeunes adultes (19–25 ans) représente ≈76 % de celle d'un adulte (592 CHF/mois). Pour un enfant (prime sans rabais « K1 »), elle est de ≈175 CHF/mois à franchise 300 (≈22 %) et de ≈192 CHF/mois à la franchise ordinaire de 0 CHF (≈25 %).
6. **Pondération :** pondérée par le nombre d'assurés genevois (OFSP, 2025), la prime moyenne (standard, franchise 300) est de **762 CHF/mois** contre 778 CHF/mois à poids égal : Assura-Basis, Mutuel, Helsana et CSS regroupent à eux quatre ≈79 % des assurés.
7. **L'écart qui compte vraiment :** entre ces quatre grands assureurs (standard, franchise 300), la prime va de 711 à 791 CHF/mois, soit **≈80 CHF/mois (≈960 CHF/an)** d'écart. **77 % des assurés genevois** sont chez un assureur plus cher que le moins cher (Assura-Basis, 23 %), dont ≈55 % (Mutuel, Helsana, CSS) paient 68 à 80 CHF/mois de plus. Les 11 assureurs sous 1 % de part de marché ne regroupent que 2,9 % des assurés. (Part de marché = assurés moyens à Genève en 2025, OFSP ; elle ne dit pas quel modèle ou quelle franchise ils ont choisi.)

## Graphiques

| | |
|---|---|
| ![Prime par assureur](outputs/figures/fr/01_sirketlere_gore_prim.png) | ![Évolution annuelle](outputs/figures/fr/02_yillara_gore_trend.png) |
| ![Effet de la franchise](outputs/figures/fr/03_franchise_etkisi.png) | ![Seuil de rentabilité](outputs/figures/fr/04_franchise_basabas.png) |
| ![Écart entre modèles](outputs/figures/fr/05_model_farki.png) | ![Classes d'âge](outputs/figures/fr/06_yas_siniflari.png) |

![Carte thermique](outputs/figures/fr/07_isi_haritasi.png)

*(Versions turques des graphiques : [README.tr.md](README.tr.md).)*

## Limites

- Uniquement les **primes de catalogue** : ni état de santé personnel, ni dépenses réelles, ni qualité réelle des prestations.
- Réductions de primes (subsides), offres promotionnelles et **assurances complémentaires (LCA) exclues**.
- L'analyse du seuil de rentabilité est simplifiée (adulte, quote-part de 10 %, plafond de 700 CHF ; maternité, forfait hospitalier, etc. non pris en compte).
- **La classification des modèles a changé en 2027** (HMO/HAM/DIV → PRAXIS/FLEX/TEL_DIG) : 2027 et les années précédentes ne sont pas comparables strictement par modèle.
- Sauf mention contraire, les assureurs ont le même poids ; la pondération par nombre d'assurés est donnée à part (résultat 6).
- Dans le fichier 2027, le tarif standard de KPT n'a pas d'option de franchise 2000 CHF (absente aussi des données brutes).
- Les noms des assureurs proviennent des listes de l'OFSP du 01.10.2024 et du 01.01.2021 (pour les assureurs disparus depuis).
- **Sous-groupes d'enfants** (fichier `Tarife.csv` de l'OFSP) : K1 = prime sans rabais ; K3 = rabais dès le 3ᵉ enfant ; K4/K5 = rabais dès le 2ᵉ/3ᵉ enfant pour tous les enfants. Seul K1 est utilisé pour comparer.
- **Correspondance des modèles 2026 → 2027** (tarifs de même nom chez le même assureur, 49 tarifs) : HMO → praxis (7 sur 8) ; médecin de famille → praxis (16 sur 24), flex (7) ; autre → télémédecine/numérique (14 sur 17), flex (3). La correspondance reste approximative.
- **Quote-part** (10 %, plafond 700 CHF/an pour un adulte, 350 CHF pour un enfant) : vérifiée sur le site de l'OFSP.
- **Zone de couverture** (fichiers OFSP `Einzugsgebiete` et `Eingeschr.-Tät.gebiete`) : à Genève, aucun des 85 tarifs alternatifs n'est limité à certaines communes et les 21 assureurs sont actifs dans tout le canton ; l'offre la moins chère est donc disponible partout. L'obligation de choisir un médecin du réseau (HMO/praxis) est une condition du modèle, non documentée dans ces fichiers.

## Source des données et licence

- **OFSP/BAG (Office fédéral de la santé publique)**, « Primes de l'assurance-maladie », opendata.swiss :
  <https://opendata.swiss/fr/dataset/health-insurance-premiums> · [priminfo.admin.ch](https://www.priminfo.admin.ch)
- Noms des assureurs : OFSP, *Liste des assureurs-maladie admis* (01.10.2024 ; 01.01.2021 pour les assureurs disparus).
- Parts de marché et zones de couverture : OFSP, fichiers `Versichertenbestand_CH`, `Einzugsgebiete`, `Eingeschr.-Tät.gebiete` (même jeu de données).
- **Note sur la licence :** le champ de licence est vide dans la fiche opendata.swiss de ce jeu de données. La source (OFSP) est citée partout.
  Vérifiez les conditions d'utilisation d'opendata.swiss/OFSP avant toute redistribution. Les fichiers CSV bruts ne sont donc pas dans le dépôt (`data/raw/*/Praemien_CH.csv`
  est dans `.gitignore`) ; ils se téléchargent avec `src/indir.py`. Les données genevoises nettoyées sont dans `data/processed/ge_primler.csv`.

## Installation et exécution

```bash
python3.11 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

python src/indir.py          # télécharge les données brutes (≈240 Mo, 2019-2027)
python src/temizle.py        # génère data/processed/ge_primler.csv
jupyter lab                  # exécuter dans l'ordre les notebooks 01, 02, 03
# graphiques en français : NB_LANG=fr jupyter nbconvert --to notebook --execute --output-dir /tmp notebooks/03_analiz_gorsellestirme.ipynb
```

`src/temizle.py` lit les noms des assureurs dans les listes PDF de `data/raw/` (présentes dans le dépôt).

```bash
streamlit run app/app.py     # tableau de bord interactif (FR/TR)
python -m pytest tests       # tests du nettoyage
```

## Structure

```
├── README.md / README.tr.md
├── plan.md
├── requirements.txt
├── data/
│   ├── raw/          # données brutes (gros CSV hors git, obtenus via src/indir.py)
│   └── processed/    # ge_primler.csv (données nettoyées)
├── notebooks/        # 01_veri_inceleme, 02_temizleme, 03_analiz_gorsellestirme
├── app/              # tableau de bord Streamlit (app.py, utils.py)
├── tests/            # tests pytest
├── src/
│   ├── indir.py      # téléchargement
│   ├── temizle.py    # fonctions de nettoyage
│   └── etiketler.py  # libellés des graphiques (TR/FR)
└── outputs/figures/  # graphiques (turc) ; fr/ = version française
```

## Colonnes des données nettoyées (`ge_primler.csv`)

`yil` (année de prime), `sirket_no` (n° OFSP), `sirket` (assureur), `yas_sinifi` (classe d'âge), `yas_alt_grubu` (sous-groupe d'âge), `kaza_dahil` (accidents inclus), `tarife_id`, `tarife_adi`, `model`,
`model_siniflamasi` (classification du modèle), `franchise` (CHF), `prim_chf_ay` (prime CHF/mois), `ordinary_franchise`, `standart_model`, `sigortali_ge` (assurés moyens à Genève, 2025), `pay_ge_yuzde` (part de marché, %).
