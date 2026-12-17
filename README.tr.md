🇫🇷 [Français](README.md) · 🇹🇷 **Türkçe**

# Cenevre'de temel sağlık sigortası primleri (2019–2027)

Cenevre kantonunda (GE) temel sağlık sigortası (LAMal/KVG) **liste primlerini** şirket, franchise, model ve yaş sınıfına göre
karşılaştıran, yıllar içindeki değişimi gösteren bir veri analizi projesi (Python, pandas, matplotlib/seaborn, Jupyter).

> **Bu proje bir analiz çalışmasıdır, finansal veya sigorta tavsiyesi değildir.**

**🔗 Etkileşimli panel (FR/TR): <https://analyse-primes-assurance-maladie.streamlit.app/>**

## Önizleme

| Genel görünüm (FR) | Şirketler (TR) |
|---|---|
| ![Genel görünüm](outputs/screenshots/panel_fr_vue_ensemble.png) | ![Şirketler](outputs/screenshots/panel_tr_sirketler.png) |
| ![Franchise ve hesaplayıcı](outputs/screenshots/panel_fr_franchise.png) | ![Mobil](outputs/screenshots/panel_fr_mobile.png) |

*Ücretsiz barındırma: uygulama uykudaysa ilk açılış birkaç saniye sürebilir.*

## Sorular

1. Şirketler arasında ne kadar fark var?
2. Franchise artınca prim ne kadar düşüyor, hangi harcama düzeyinde hangi franchise mantıklı?
3. HMO / aile doktoru / telemedizin gibi alternatif modeller ne kadar ucuz?
4. En ucuz ve en pahalı teklifler hangileri?
5. Primler 2019'dan bu yana nasıl değişti?
6. Yaş sınıfları arasındaki fark nedir?

Aksi belirtilmedikçe: **yetişkin (26+), kaza kapsamı dahil, aylık prim (CHF/ay), prim yılı 2027** (BAG, Eylül 2026'da yayınladı).

## Ana bulgular (2027, yetişkin, kaza dahil)

1. **Şirket farkı büyük.** Standart modelde, franchise 300 CHF ile en ucuz şirket 711 CHF/ay (Assura-Basis), en pahalısı 916 CHF/ay (rhenusana).
   Fark 204 CHF/ay, yani **yaklaşık 2.450 CHF/yıl**; ortalama 778 CHF/ay. Tüm modeller dahil 106 teklifte en ucuzla en pahalı arası 304 CHF/ay (3.648 CHF/yıl).
   **Dikkat:** en pahalı şirketlerin (rhenusana, Agrisano, vita surselva) Cenevre'de 2025'te sırasıyla 3, 13 ve ≈0 sigortalısı vardı; bu en yüksek fark bu yüzden teoriktir (bulgu 7'ye bakın).
2. **Franchise 300 → 2500 CHF ortalama 128 CHF/ay (≈1.540 CHF/yıl) tasarruf** sağlıyor (778 → 650 CHF/ay). Karşılığında en kötü durumda
   cepten ödeme 2.200 CHF artıyor. Yasal katılım payı kuralıyla (%10, yıllık en fazla 700 CHF) başabaş noktası **yıllık ≈2.000 CHF sağlık harcaması**:
   bunun altında 2500 CHF, üstünde 300 CHF franchise toplamda daha ucuz çıkıyor.
3. **Alternatif modeller ortalama %12–14 daha ucuz** (aynı şirketin standart tarifesine göre, franchise 300). 2027'de praxis (aile doktoru/HMO/ağ) %14,3,
   flex %12,1, telmed/dijital %12,0; 2026'da HMO %13,7, aile doktoru %11,6. İndirim 2019'dan beri istikrarlı. Genel olarak en ucuz teklif
   Assura-Basis'in "QualiMed" (flex) tarifesi: 611,7 CHF/ay.
4. **Primler 2019–2027'de yaklaşık %21 arttı** (standart model ort. 642 → 778 CHF/ay). En büyük sıçramalar 2024 (+%6,6) ve 2025 (+%5,0); 2027 artışı +%1,9.
   Şirket sayısı aynı dönemde 36'dan 21'e düştü (birleşme/çekilme).
5. **Yaş sınıfı:** genç yetişkin (19–25) primi yetişkinin ≈%76'sı (592 CHF/ay). Çocuk için (indirimsiz "K1" primi) franchise 300'de ≈175 CHF/ay (≈%22), çocuğun kendi standart franchise'ı olan 0 CHF'de ≈192 CHF/ay (≈%25).
6. **Ağırlıklandırma:** Cenevre'deki sigortalı sayısına göre (BAG, 2025) ağırlıklı ortalama prim (standart, franchise 300) **762 CHF/ay**; eşit ağırlıkla 778 CHF/ay. Assura-Basis, Mutuel, Helsana ve CSS birlikte sigortalıların ≈%79'unu kapsıyor.
7. **Gerçekten önemli fark:** bu dört büyük şirket arasında (standart, franchise 300) prim 711 ile 791 CHF/ay arasında, yani **≈80 CHF/ay (≈960 CHF/yıl)** fark var. **Cenevre sigortalılarının %77'si** en ucuz şirketten (Assura-Basis, %23) daha pahalı bir şirkette; bunların ≈%55'i (Mutuel, Helsana, CSS) ayda 68–80 CHF fazla ödüyor. Pazar payı %1'in altındaki 11 şirket sigortalıların yalnızca %2,9'unu kapsıyor. (Pazar payı = Cenevre'deki 2025 ortalama sigortalı sayısı, BAG; sigortalıların hangi model ve franchise'ı seçtiğini söylemez.)

## Grafikler

| | |
|---|---|
| ![Şirketlere göre prim](outputs/figures/01_sirketlere_gore_prim.png) | ![Yıllara göre trend](outputs/figures/02_yillara_gore_trend.png) |
| ![Franchise etkisi](outputs/figures/03_franchise_etkisi.png) | ![Franchise başabaş](outputs/figures/04_franchise_basabas.png) |
| ![Model farkı](outputs/figures/05_model_farki.png) | ![Yaş sınıfları](outputs/figures/06_yas_siniflari.png) |

![Isı haritası](outputs/figures/07_isi_haritasi.png)

## Sınırlamalar

- Yalnızca **liste (tarife) fiyatları**: kişisel sağlık durumu, gerçek harcama ve gerçek hizmet kalitesi yok.
- Prim sübvansiyonları (prim indirimi), şirket kampanyaları ve **tamamlayıcı sigortalar (LCA/VVG) kapsam dışı**.
- Başabaş analizi basitleştirilmiştir (yetişkin, %10 katılım payı, 700 CHF tavan varsayımı; doğum, hastane günlük ücreti vb. dikkate alınmadı).
- **Model sınıflandırması 2027'de değişti** (HMO/HAM/DIV → PRAXIS/FLEX/TEL_DIG); 2027 ile önceki yıllar model bazında birebir kıyaslanamaz.
- Aksi belirtilmedikçe şirketler eşit ağırlıkla sayıldı; müşteri sayısına göre ağırlıklı sonuç ayrıca verildi (bulgu 6).
- KPT'nin standart tarifesinde 2027 dosyasında 2000 CHF franchise seçeneği yok (ham veride de yok).
- Şirket adları BAG'ın 01.10.2024 ve (artık olmayan şirketler için) 01.01.2021 listelerinden alındı.
- **Çocuk alt grupları** (BAG `Tarife.csv`): K1 = indirimsiz prim; K3 = 3. çocuktan itibaren indirim; K4/K5 = tüm çocuklara 2./3. çocuktan itibaren indirim. Karşılaştırmada yalnızca K1 kullanıldı.
- **2026 → 2027 model eşlemesi** (aynı şirketin aynı adlı 49 tarifesi): HMO → praxis (8'in 7'si); aile doktoru → praxis (24'ün 16'sı), flex (7); diğer → telmed/dijital (17'nin 14'ü), flex (3). Eşleme yaklaşıktır.
- **Katılım payı** (%10, yıllık tavan yetişkin 700 / çocuk 350 CHF) BAG sitesinden doğrulandı.
- **Kapsama alanı** (BAG `Einzugsgebiete` ve `Eingeschr.-Tät.gebiete` dosyaları): Cenevre'de 85 alternatif tarifenin hiçbiri belirli belediyelerle sınırlı değil ve 21 şirketin hepsi tüm kantonda faaliyette; yani en ucuz teklif her yerde alınabilir. Ağ içi doktor seçme zorunluluğu (HMO/praxis) model koşuludur, bu dosyalarda yer almaz.

## Veri kaynağı ve lisans

- **BAG/OFSP (Federal Halk Sağlığı Dairesi)**, "Krankenversicherungsprämien / Primes de l'assurance-maladie", opendata.swiss:
  <https://opendata.swiss/de/dataset/health-insurance-premiums> · [priminfo.admin.ch](https://www.priminfo.admin.ch)
- Şirket adları: BAG, *Verzeichnis der zugelassenen Krankenversicherer* (01.10.2024; kapanmış şirketler için 01.01.2021).
- Pazar payları ve kapsama alanları: BAG, `Versichertenbestand_CH`, `Einzugsgebiete`, `Eingeschr.-Tät.gebiete` dosyaları (aynı veri seti).
- **Lisans notu:** opendata.swiss katalog kaydında bu veri seti için lisans alanı boş. Kaynak (BAG/OFSP) her yerde belirtilmiştir.
  Yeniden dağıtım için opendata.swiss/BAG kullanım koşullarını kontrol edin. Bu nedenle ham CSV dosyaları depoya konmadı (`data/raw/*/Praemien_CH.csv`
  `.gitignore`'da); `src/indir.py` ile indirilir. Temizlenmiş Cenevre verisi `data/processed/ge_primler.csv` içindedir.

## Kurulum ve çalıştırma

```bash
python3.11 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

python src/indir.py          # ham veriyi indir (≈240 MB, 2019-2027)
python src/temizle.py        # data/processed/ge_primler.csv üret
jupyter lab                  # notebooks/ içindeki 01, 02, 03'ü sırayla çalıştır
# Fransızca grafikler: NB_LANG=fr jupyter nbconvert --to notebook --execute --output-dir /tmp notebooks/03_analiz_gorsellestirme.ipynb
```

`src/temizle.py` şirket adlarını `data/raw/` altındaki BAG liste PDF'lerinden okur (depoda mevcut).

```bash
streamlit run app/app.py     # etkileşimli panel (FR/TR)
python -m pytest tests       # temizleme testleri
```

## Yapı

```
├── README.md / README.tr.md
├── plan.md
├── requirements.txt
├── data/
│   ├── raw/          # ham dosyalar (büyük CSV'ler git'te yok, src/indir.py ile gelir)
│   └── processed/    # ge_primler.csv (temiz veri)
├── app/              # Streamlit paneli (app.py, utils.py)
├── tests/            # pytest testleri
├── notebooks/
│   ├── 01_veri_inceleme.ipynb
│   ├── 02_temizleme.ipynb
│   └── 03_analiz_gorsellestirme.ipynb
├── src/
│   ├── indir.py      # veri indirme
│   ├── temizle.py    # temizleme fonksiyonları
│   └── etiketler.py  # grafik etiketleri (TR/FR)
└── outputs/figures/  # Türkçe grafikler; fr/ = Fransızca sürüm
```

## Temiz veri sütunları (`ge_primler.csv`)

`yil` (prim yılı), `sirket_no` (BAG no), `sirket`, `yas_sinifi`, `yas_alt_grubu`, `kaza_dahil`, `tarife_id`, `tarife_adi`, `model`,
`model_siniflamasi`, `franchise` (CHF), `prim_chf_ay`, `ordinary_franchise`, `standart_model`, `sigortali_ge` (Cenevre'deki 2025 ortalama sigortalı sayısı), `pay_ge_yuzde` (pazar payı, %).
