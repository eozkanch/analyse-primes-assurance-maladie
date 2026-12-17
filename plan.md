# Cenevre Sağlık Sigortası Primi Karşılaştırması: Yapılacaklar

> Amaç: Cenevre'de (kanton GE) temel sağlık sigortası (LAMal/KVG) primlerini
> şirket, franchise, yaş grubu ve model bazında analiz etmek; yıllar içindeki
> değişimi göstermek; sonucu GitHub'da portföy projesi olarak yayınlamak.
>
> **Not:** Bu proje bir analiz çalışmasıdır, finansal veya sigorta tavsiyesi değildir.
>
> **Dil ilkesi:** Proje çıktıları **iki dilli (Fransızca + Türkçe)** olur: README, grafikler, panel. Bu plan dosyası yalnızca Türkçedir. Veri kaynağı Almanca/Fransızca olduğu için Fransızca öncelikli, Türkçe ikinci dildir.

---

## 1. Teknolojiler

| Alan | Araç | Neden |
|---|---|---|
| Dil | **Python 3.11+** | Veri analizinde standart |
| Veri işleme | **pandas** | Tablo temizleme ve gruplama |
| Görselleştirme | **matplotlib**, **seaborn** veya **plotly** | Grafikler (plotly etkileşimli) |
| Ortam | **Jupyter Notebook** (VS Code veya JupyterLab) | Adım adım analiz ve anlatım |
| Sürüm kontrolü | **Git + GitHub** | Portföy olarak yayınlama |
| Paket yönetimi | **venv** + `requirements.txt` | Tekrarlanabilir kurulum |
| PDF okuma | **pypdf** | BAG şirket listesinden şirket adlarını almak |
| (İsteğe bağlı) Panel | **Streamlit** | Etkileşimli web arayüzü |
| (İsteğe bağlı) Harita | **geopandas / folium** | Bölge (prime region) haritası |

## 2. Klasör yapısı

```
Cenevre'de sağlık sigortası primi karşılaştırması/   (GitHub: analyse-primes-assurance-maladie)
├── README.md            # Fransızca
├── README.tr.md         # Türkçe
├── plan.md              # bu dosya (yalnızca Türkçe)
├── requirements.txt     # doğrudan bağımlılıklar (requirements.lock.txt = tam kilit)
├── .gitignore
├── data/
│   ├── raw/             # ham dosyalar (büyük CSV'ler git'te yok, src/indir.py ile iner)
│   └── processed/       # ge_primler.csv (temiz veri)
├── notebooks/
│   ├── 01_veri_inceleme.ipynb
│   ├── 02_temizleme.ipynb
│   └── 03_analiz_gorsellestirme.ipynb
├── src/
│   ├── indir.py         # veri indirme (CKAN API)
│   ├── temizle.py       # temizleme fonksiyonları
│   └── etiketler.py     # grafik etiketleri (TR/FR sözlüğü)
├── outputs/
│   └── figures/         # Türkçe grafikler
│       └── fr/          # Fransızca grafikler
├── app/                 # Aşama 2: Streamlit paneli (app.py, utils.py)
└── tests/               # pytest testleri
```

## 3. Yapılacaklar

### A. Hazırlık
- [x] Python kurulumunu kontrol et (`python3 --version`)
- [x] Sanal ortam oluştur (`python3 -m venv .venv`) ve aktive et
- [x] Kütüphaneleri kur: `pandas matplotlib seaborn plotly jupyter openpyxl requests`
- [x] `requirements.txt` oluştur (`pip freeze > requirements.txt`)
- [x] `git init` yap, `.gitignore` ekle (`.venv/`, `.ipynb_checkpoints/`, `__pycache__/`)
- [x] GitHub'da boş bir depo (repo) aç

### B. Veri toplama
- [x] Kaynağı bul: opendata.swiss içinde "Krankenversicherungsprämien / Primes de l'assurance-maladie" ve priminfo.admin.ch (BAG/OFSP)
- [x] Veri setinin **lisansını ve kaynak gösterme şartını** kontrol et, README'ye yaz
- [x] Birkaç yılın dosyasını indir (örn. son 5–8 yıl) ve `data/raw/` altına koy
- [x] Veri sözlüğünü (sütun açıklamaları) oku, kendi notlarına yaz
- [x] İndirmeyi otomatikleştirmek istersen `requests` ile basit bir script yaz (isteğe bağlı)

### C. Veri inceleme
- [x] Dosyayı pandas ile aç, `head()`, `info()`, `describe()` çıktılarına bak
- [x] Sütunları anla: kanton, bölge, sigorta şirketi, yaş sınıfı, franchise, model, kaza kapsamı, prim
- [x] Eksik ve tutarsız değerleri listele
- [x] Yıllar arasında sütun adı/format farkı var mı kontrol et

### D. Temizleme
- [x] Sadece **Cenevre (GE)** satırlarını filtrele
- [x] Sütun adlarını sadeleştir (küçük harf, alt çizgi, Türkçe veya İngilizce tutarlı)
- [x] Veri tiplerini düzelt (prim: sayısal, yıl: tamsayı)
- [x] Yıl bilgisini ekle ve yılları tek tabloda birleştir
- [x] Yaş sınıflarını anlamlı etiketlere çevir (yetişkin, genç yetişkin, çocuk)
- [x] Temiz veriyi `data/processed/` altına CSV olarak kaydet

### E. Analiz soruları
- [x] Şirketlere göre ortalama aylık prim (yetişkin, franchise 300 CHF ve 2500 CHF)
- [x] Franchise artınca prim ne kadar düşüyor? (yıllık tasarruf hesabı)
- [x] Model farkı: standart, HMO, aile doktoru (HAM/Médecin de famille) modelleri arasında fark
- [x] En ucuz 5 ve en pahalı 5 teklif
- [x] Yıllara göre prim değişimi (yüzde artış, şirket bazlı)
- [x] Yaş sınıfları arası fark
- [x] (İsteğe bağlı) Franchise başabaş analizi: yıllık sağlık harcaması hangi seviyedeyse hangi franchise daha avantajlı?

### F. Görselleştirme
- [x] Çubuk grafik: şirketlere göre ortalama prim
- [x] Çizgi grafik: yıllara göre prim trendi
- [x] Franchise etkisi grafiği
- [x] Isı haritası (şirket × franchise)
- [x] Grafikleri `outputs/figures/` altına PNG olarak kaydet
- [x] Renk ve başlıklar tutarlı, eksenler etiketli, birimler (CHF/ay) yazılı

### G. Yorum ve sınırlamalar
- [x] 3–5 maddelik ana bulgu özeti yaz
- [x] Sınırlamaları yaz: sadece liste fiyatları, kişisel sağlık durumu ve gerçek harcama yok, indirimler ve tamamlayıcı sigorta kapsam dışı
- [x] "Bu bir analiz, tavsiye değildir" notunu ekle

### H. GitHub ve sunum
- [x] README.md yaz: soru, veri kaynağı, yöntem, ana grafikler, bulgular, kurulum ve çalıştırma adımları
- [x] Notebook'ları baştan sona çalıştırıp hatasız olduğunu doğrula
- [x] İlk commit ve `git push`
- [ ] Depo açıklaması ve etiketler (topics): `data-analysis`, `python`, `switzerland`, `open-data`
- [ ] LinkedIn'de kısa bir paylaşım ve CV'ye proje linki ekle

### H2. İki dillilik (FR + TR)
- [x] README'yi iki dilde yaz (`README.md` Fransızca, `README.tr.md` Türkçe, üstte dil geçiş bağlantısı)
- [x] Grafikleri Fransızca da üret (`outputs/figures/fr/`)
- [x] Notebook 03'e dil seçeneği ekle (`NB_LANG=fr`, etiketler `src/etiketler.py` içinde; tek kod, çift bakım yok)
- [x] Notebook açıklama metinlerinin Fransızca sürümünü ekle (veya her notebook'a kısa FR özet)
- [ ] Depo açıklamasını (About) Fransızca ve Türkçe yaz

### H3. Bilinen eksikler ve iyileştirmeler
- [ ] Kod için lisans seç ve `LICENSE` dosyası ekle (veri lisansı ayrı; README'de belirtildi)
- [x] `requirements.txt` çok uzun (111 satır, `pip freeze`). Sadece doğrudan bağımlılıkları içeren sade bir dosya yap
- [x] `src/temizle.py` için küçük testler (model eşleme, franchise ayrıştırma, mükerrer kontrolü)
- [x] Adı bulunamayan eski şirketleri (BAG-xxx) güncel BAG listesiyle eşle (2026 listesi otomatik indirmede engellendi, elle indir)
- [x] Şirketleri müşteri sayısına göre ağırlıklandır (`Versichertenbestand_CH.csv`), ağırlıklı ve ağırlıksız ortalamayı karşılaştır
- [x] Kapsama alanı kontrolü: `Einzugsgebiete` ve `Eingeschr.-Tät.gebiete` dosyalarında Cenevre'de kısıtlı tarife/şirket yok (notebook 03, README)
- [x] Pazar payı sütunlarını (`sigortali_ge`, `pay_ge_yuzde`) temiz veriye, panele (tablo, hover, yorum cümlesi) ve README'ye ekle
- [x] "En pahalı teklif" yanıltıcı olmasın: en pahalı şirketlerin sigortalı sayısını göster (README bulgu 7, panel özet kutusu)

- [x] Çocuk alt gruplarının (K1–K5) anlamını BAG kaynağından doğrula ve README'ye yaz
- [x] Başabaş analizindeki yasal varsayımları (katılım payı %10, tavan yetişkin 700 / çocuk 350 CHF) resmi kaynaktan doğrula
- [x] 2027 model sınıflandırması ile eski sınıflandırma arasında bir eşleme tablosu hazırla (ör. PRAXIS ≈ HMO + aile doktoru) ve sınırlamalarını yaz
- [x] Notebook çıktılarını temizleyip yeniden çalıştır (karar: çıktılar GitHub'da görünsün diye notebook'larda bırakıldı, `nbstripout` kullanılmadı)

### I. Genişletme (isteğe bağlı)
- [x] Streamlit paneli: kullanıcı yaş ve franchise seçer, ortalama primleri görür (`app/app.py`, yerelde çalışıyor)
- [ ] Başka kantonlarla karşılaştırma (GE, VD, ZH)
- [ ] Kira fiyatları projesini ikinci portföy projesi yap

---

## 4. Tahmini süre
| Aşama | Süre |
|---|---|
| Hazırlık + veri toplama | 2–3 saat |
| İnceleme + temizleme | 3–5 saat |
| Analiz + grafikler | 4–6 saat |
| README + GitHub (iki dilli) | 3–4 saat |
| **Aşama 1 toplam** | **~1–2 hafta sonu** |
| Aşama 2: panel (Streamlit, iki dilli) | 1–2 hafta sonu |

## 5. Kaynaklar
- opendata.swiss (arama: Krankenversicherungsprämien)
- priminfo.admin.ch (BAG/OFSP prim bilgisi)
- BFS/OFS: bfs.admin.ch
- BAG/OFSP, Verzeichnis der zugelassenen Krankenversicherer (şirket numarası → ad): bag.admin.ch / priminfo.admin.ch
- Streamlit dokümantasyonu: docs.streamlit.io · Plotly: plotly.com/python
- pandas dokümantasyonu: pandas.pydata.org


---

# Aşama 2: Web paneli (Streamlit)

> Ön koşul: Aşama 1 bitmiş, analiz ve README hazır. Aynı depoda (`analyse-primes-assurance-maladie`) `panel` dalında çalışılır.
> Panel **iki dilli (FR + TR)** olur; dil seçici kenar çubuğunda durur, varsayılan Fransızca.

### J. Hazırlık
- [x] Aşama 1'in son halini `main` dalına commit'le (çalışan bir temel olsun)
- [x] Yeni dal aç: `git checkout -b panel` (atlandı: doğrudan `main`'de çalışıldı)
- [x] `streamlit` ve `plotly` kütüphanelerini kur, `requirements.txt` dosyasını güncelle
- [x] Klasöre `app/` ekle: `app/app.py` (ana dosya) ve gerekirse `app/utils.py`

### K. Veriyi panele hazırla
- [x] Mevcut `data/processed/ge_primler.csv` (46.668 satır, ≈5 MB) panel için yeterince küçük, `.parquet` gerekmedi
- [x] Sadece panelde gereken sütunları tut (yıl, şirket, yaş sınıfı, kaza dahil, franchise, model, model sınıflandırması, tarife adı, prim)
- [x] Dosya boyutunu kontrol et (GitHub için 100 MB sınırının çok altında olsun)
- [x] Veri okumayı `@st.cache_data` ile önbelleğe al (panel hızlı açılsın)

### L. Panel arayüzü
- [x] Başlık ve kısa açıklama (Fransızca ve Türkçe, dil seçici ile)
- [x] Kenar çubuğu (sidebar) filtreleri:
  - [x] Yıl
  - [x] Yaş sınıfı (yetişkin, genç yetişkin, çocuk)
  - [x] Kaza kapsamı (dahil / hariç)
  - [x] Franchise (yaş sınıfına göre seçenekler değişir: çocuk 0–600, yetişkin 300–2500)
  - [x] Model (2019–2026: standart, HMO, aile doktoru, diğer · 2027: standart, praxis, flex, telmed/dijital; sınıflandırma değişikliğini panelde açıkla)
  - [x] Şirket (çoklu seçim)
- [x] Ana alan: filtreye göre güncellenen tablo (en ucuzdan pahalıya)
- [x] Özet kutuları: en ucuz teklif, ortalama prim, en pahalı teklif
- [x] Plotly grafikleri:
  - [x] Şirketlere göre prim (çubuk)
  - [x] Yıllara göre trend (çizgi)
  - [x] Franchise etkisi
- [x] "Franchise tasarruf hesaplayıcı": kullanıcı franchise seçer, yıllık prim farkını ve başabaş harcamasını görür (varsayımlar görünür olsun)
- [x] Tablo verisini CSV olarak indirme düğmesi (isteğe bağlı)

### M. Sorumluluk ve güven
- [x] Sayfanın altına açık uyarı ekle (FR + TR): "Bu panel bir veri analizi çalışmasıdır, sigorta tavsiyesi veya resmi karşılaştırma aracı değildir. Güncel primler için priminfo.admin.ch'e bakın."
- [x] Veri kaynağı ve lisansı (OFSP/BAG, opendata.swiss) panelde belirt
- [x] Verinin hangi yıllara ait olduğunu ve son güncelleme tarihini göster

### N. Test
- [x] Yerelde çalıştır: `streamlit run app/app.py`
- [x] Tüm filtre kombinasyonlarını dene (boş sonuç çıkarsa "veri yok" mesajı göster)
- [x] Mobil ekran görünümünü kontrol et (390 px emülasyonla yapıldı; kenar çubuğu açık başlıyordu, `auto` ile düzeltildi; gerçek telefon sizde)
- [x] Her iki dilde de metin, grafik başlığı ve uyarıların tam çevrildiğini kontrol et
- [x] Hata ve uyarıları temizle (terminal çıktısına bak)

### O. Yayınlama (ücretsiz)
- [x] `requirements.txt` içinde panelin tüm bağımlılıkları olduğunu doğrula
- [x] `panel` dalını `main`'e birleştir ve GitHub'a gönder (ayrı dal açılmadı, doğrudan `main`'e gönderildi)
- [x] share.streamlit.io (Streamlit Community Cloud) hesabını GitHub ile bağla
- [x] Depoyu, dalı (`main`) ve ana dosyayı (`app/app.py`) seçip yayınla
- [ ] Canlı bağlantıyı test et (başka tarayıcı ve telefondan): giriş istemeden açıldığı doğrulandı; panel içeriği ve telefon görünümü sizin kontrolünüzde

### P. Cilalama ve paylaşım
- [x] README'ye canlı panel bağlantısı ekle (iki README'de)
- [x] README'ye panel ekran görüntüsü ekle (5 görüntü `outputs/screenshots/`, iki README'de)
- [ ] GitHub depo sayfasında "Website" alanına panel linkini yaz
- [ ] LinkedIn'de kısa bir paylaşım yaz ve CV/profile projeyi ekle
- [ ] Küçük bir demo GIF/ekran görüntüsü kaydet (isteğe bağlı)

### Q. Alternatif: GitHub Pages (statik, daha basit)
- [ ] Plotly grafiklerini HTML olarak kaydet: `fig.write_html("docs/index.html")`
- [ ] GitHub depo ayarlarından Pages'i `docs/` klasöründen etkinleştir
- [ ] Etkileşim sınırlı olduğu için yalnızca Streamlit zor gelirse tercih et
