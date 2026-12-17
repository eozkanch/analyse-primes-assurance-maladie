# Streamlit paneli: görsellik ve kullanıcı deneyimi (UX) rehberi

> Hedef: `geneve-primes-lamal` panelini (streamlit.app) hızlı, temiz, anlaşılır
> ve profesyonel göstermek.
>
> **Not:** Streamlit sürümleri hızlı değişir. Aşağıdaki özelliklerin bir kısmı yeni
> sürümlerde bulunur. Kullandığın sürümde yoksa docs.streamlit.io'dan kontrol et.

---

## 1. Temel ilke: Kullanıcı 5 saniyede ne öğreneceğini anlamalı

- [x] Sayfanın en üstünde **tek cümlelik amaç**: "Cenevre'de LAMal primleri: şirket, franchise ve modele göre karşılaştırma."
- [x] İlk ekranda **sonuç görünsün** (varsayılan filtrelerle dolu grafik ve özet kutuları). Kullanıcı boş sayfayla karşılaşmasın.
- [x] Önce **özet**, sonra **detay** (piramit yapısı): özet kutuları → ana grafik → tablo → yöntem notları.
- [x] Her ekranda **tek ana mesaj**. Çok grafik yerine az ama net grafik.

---

## 2. Sayfa yapısı ve düzen

- [x] `st.set_page_config` ile ayarla: (sidebar `auto`: telefonda `expanded` içeriği kapatıyordu)
  - `page_title`, `page_icon` (emoji veya küçük bir logo), `layout="wide"`, `initial_sidebar_state="expanded"`
- [x] **Sidebar:** sadece filtreler (yıl, yaş sınıfı, franchise, model, şirket)
- [x] **Ana alan:** özet kutuları, grafikler, tablo
- [x] `st.tabs` ile içeriği bölümle: `Genel görünüm | Şirket karşılaştırma | Yıllık trend | Franchise hesaplayıcı | Yöntem`
- [x] `st.columns` ile yan yana yerleşim (özet kutuları 3–4 sütun)
- [x] `st.container(border=True)` ile kart görünümü (özet kutularında)
- [ ] `st.expander` ile ikincil bilgileri gizle (yöntem, veri sözlüğü, sınırlamalar)
- [ ] Çok sayfalı yapı gerekirse `st.navigation` / `st.Page` (yeni sürümler) veya `pages/` klasörü

---

## 3. Görsel tasarım (tema ve renk)

- [x] `.streamlit/config.toml` ile **tutarlı bir tema** tanımla:
  ```toml
  [theme]
  primaryColor = "#C8102E"          # İsviçre kırmızısı (vurgu)
  backgroundColor = "#FFFFFF"
  secondaryBackgroundColor = "#F4F6F8"
  textColor = "#1F2933"
  font = "sans serif"
  ```
- [x] **En fazla 2 vurgu rengi + nötr tonlar.** Gökkuşağı grafik yok.
- [ ] Şirketler için **tutarlı renk eşlemesi:** her şirketin rengi tüm grafiklerde aynı olsun
- [x] Renk körlüğüne uygun palet kullan (ör. Okabe-Ito veya Plotly "Safe")
- [x] Yeterli **kontrast** (metin/arka plan) ve okunaklı yazı boyutu
- [ ] **Açık/koyu tema** ikisinde de test et (Streamlit kullanıcının sistem temasına uyabilir)
- [ ] Gerekirse küçük bir **özel CSS** (`st.markdown(..., unsafe_allow_html=True)`) ile boşluk, kart gölgesi, başlık ince ayarı. Aşırıya kaçma, Streamlit güncellemelerinde bozulabilir.
- [x] Gereksiz Streamlit arayüz öğelerini azalt (ör. başlık linkleri, fazla boşluk)

---

## 4. Grafikler (en kritik kısım)

- [x] **Plotly** ile etkileşimli grafikler (hover, zoom, açılır etiketler)
- [x] Her grafikte: **net başlık, eksen etiketi, birim (CHF/ay)**, gereksiz çizgi ve 3D yok
- [x] Hover'da anlamlı bilgi: şirket, prim, franchise, yıl (`hovertemplate`)
- [x] **Doğru grafik türü:**
  - Karşılaştırma → yatay çubuk (sıralı)
  - Zaman → çizgi
  - İki boyutlu karşılaştırma (şirket × franchise) → ısı haritası
- [x] Çubuk grafiklerde **sıralama** (en ucuz üstte)
- [x] En ucuz teklifi **vurgula** (renkle veya etiketle)
- [x] Eksenleri 0'dan başlat (çubuk grafikte yanıltıcı olmasın)
- [x] Aynı grafik şablonu (`plotly template`, font, renkler) her yerde
- [x] Mobilde okunur olsun (etiketler üst üste binmesin)
- [x] Grafik yanında **tek cümlelik yorum** ("Franchise 2500 CHF'de prim ortalama %X daha düşük")

---

## 5. Veri tablosu

- [x] `st.dataframe` ile **`column_config`** kullan:
  - Para birimi formatı (`CHF 412.50`)
  - Prim sütununda **ProgressColumn** veya renk skalası
  - Sütun başlıklarını anlaşılır yap (`sirket` → `Şirket`)
- [x] **Sıralama ve filtreleme** hazır gelsin, varsayılan en ucuzdan pahalıya
- [x] Tabloyu **CSV indir** düğmesiyle (`st.download_button`) sun
- [x] Çok sütunlu tabloyu daralt, sadece gerekli sütunlar görünsün

---

## 6. Etkileşim ve kullanım kolaylığı

- [x] **Akıllı varsayılanlar:** yetişkin, franchise 300 veya 2500, en güncel yıl
- [ ] Filtreleri **`st.form` ile gruplayıp** "Uygula" düğmesi ver (her tıklamada yeniden çalışmasın, yavaşsa)
- [x] Çok seçenekli alanlarda `st.multiselect`, az seçenekte `st.segmented_control` / `st.pills` / `st.radio` (yatay) (az seçenekte `radio` kullanıldı)
- [x] **"Filtreleri sıfırla"** düğmesi
- [x] **Seçimi URL'ye yaz** (`st.query_params`): kullanıcı link paylaşınca aynı görünüm açılsın
- [x] **Boş sonuç durumu:** "Bu filtrelerle veri bulunamadı. Filtreleri genişletin." mesajı (hata değil)
- [x] Anlaşılmayan terimler için **yardım ipuçları** (`help=` parametresi): franchise, HMO, HAM, prime region
- [x] **Franchise tasarruf hesaplayıcı:** kullanıcı tahmini yıllık sağlık harcamasını girer, hangi franchise'in avantajlı olduğunu görür
- [ ] `st.toast` / `st.success` ile kısa geri bildirim (ör. "CSV indirildi")

---

## 7. Performans (hız = iyi deneyim)

- [x] Veri okumayı **`@st.cache_data`** ile önbellekle
- [x] Veriyi küçük ve **Parquet/CSV** olarak sakla, sadece gerekli sütunlar (CSV, ≈5 MB)
- [x] Ağır hesaplamayı panelde değil, **notebook/script'te önceden yap**, paneli sadece göster (hesaplar hafif; veri önceden temizlendi)
- [ ] Uzun işlemlerde `st.spinner` / `st.status`
- [ ] Gereksiz tekrar çizimleri azalt (aynı grafiği iki yerde yeniden hesaplama)
- [x] Streamlit Cloud ücretsiz planı **uykuya geçebilir** (ilk açılış yavaş). README'ye not ekle veya düzenli ziyaret ayarla

---

## 8. Dil ve içerik

- [x] **Çift dil (FR/EN)** seçeneği: sidebar'da dil seçici (basit sözlük ile metinleri değiştir) (projenin ilkesi gereği FR/TR; EN yok)
- [x] Sade dil, jargon az. Teknik terimler yanında kısa açıklama
- [x] Sayı formatı İsviçre standardı: `CHF 1'234.50` (özet kutuları ve hesaplayıcıda; tabloda `CHF 611.70`)
- [x] Başlıklar ve etiketler tutarlı (aynı kavram her yerde aynı adla)

---

## 9. Güven, doğruluk ve sorumluluk

- [x] Her sayfada altta **uyarı**:
  > "Bu panel bir veri analizi çalışmasıdır, sigorta tavsiyesi veya resmi karşılaştırma aracı değildir. Güncel primler için priminfo.admin.ch'e bakın."
- [x] **Veri kaynağı ve lisans** (OFSP/BAG, opendata.swiss) ve **son güncelleme tarihi** görünür
- [x] **Yöntem bölümü:** hangi veriler, hangi filtreler, sınırlamalar (liste fiyatları, kişisel sağlık durumu yok)
- [x] Hiçbir kişisel veri toplama. Analitik eklersen kullanıcıya bildir
- [x] Hesaplayıcıda "tahmindir" ibaresi

---

## 10. Erişilebilirlik ve mobil

- [x] Telefonda test et (sidebar kapanıyor mu, grafikler sığıyor mu) (390 px emülasyon; gerçek cihaz değil)
- [x] Renge tek başına güvenme (etiket, desen veya değer yaz)
- [x] Yeterli yazı boyutu, kontrast
- [x] Grafiklere **metinsel özet** ekle (ekran okuyucu ve hızlı okuma için)
- [ ] Klavyeyle gezinilebilirlik (standart widget'lar çoğunlukla destekler)

---

## 11. Profesyonel dokunuşlar

- [ ] Üstte küçük **logo/ikon** (`st.logo`, yeni sürümler) veya basit başlık görseli
- [x] **Hakkında / Yazar** bölümü: kim yaptı, GitHub bağlantısı, iletişim
- [x] **GitHub deposuna link** (kaynak kod)
- [x] Footer: veri kaynağı, sürüm, tarih
- [ ] Özel alan adı istersen (Streamlit Cloud ayarları) veya Vercel kişisel sitenden link ver
- [x] README'de panel için **ekran görüntüsü ve kısa GIF** (GIF yok)
- [ ] Paylaşımda önizleme için panel başlığı ve açıklamasını net yaz

---

## 12. Yayın öncesi kontrol listesi

- [x] İlk ekran 5 saniyede anlaşılıyor mu?
- [x] Varsayılan görünümde grafik ve özet var mı?
- [x] Tüm filtre kombinasyonları hata vermeden çalışıyor mu?
- [x] Boş sonuç durumu düzgün mü?
- [ ] Telefonda ve açık/koyu temada test edildi mi?
- [x] Uyarı, kaynak ve tarih bilgileri görünüyor mu?
- [ ] Yükleme süresi makul mü (ilk açılış hariç)?
- [ ] Terminal ve tarayıcı konsolunda hata/uyarı yok mu?
- [ ] 2–3 kişiye göster, **yardımsız** kullanabiliyorlar mı? (en değerli test)

---

## Önerilen uygulama sırası
1. Tema ve sayfa yapısı (bölüm 2–3)
2. Grafik ve tablo kalitesi (4–5)
3. Etkileşim ve hesaplayıcı (6)
4. Performans ve hata durumları (7)
5. Dil, güven ve erişilebilirlik (8–10)
6. Cilalama ve yayın kontrolü (11–12)
