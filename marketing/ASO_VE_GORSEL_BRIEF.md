# TrackLens — ASO, Telif Uyumu ve Mağaza Görsel Brief'i (v1.4)

Bu doküman **Pazarlama** sohbeti tarafından hazırlanmış olup **Yayınlayıcı** sohbetine mağaza girişleri, görsel üretimi ve portföy senkronizasyonu için devredilen resmi kılavuzdur. Tüm mağaza metinleri [store-metadata.json](file:///c:/Users/90536/Desktop/Projeler/Tracklens/store-metadata.json) dosyasında hazırdır.

---

## 1. Meta / Instagram Telif Kuralları & Mağaza Onay Kırmızı Çizgileri

Apple (Guideline 5.2.1 & 2.3.7), Google Play (Impersonation / Intellectual Property) ve Huawei AppGallery inceleme ekipleri, sosyal medya yardımcı uygulamalarında marka ihlallerine karşı **sıfır tolerans** uygular.

### Yapılmayacaklar (Ret Sebepleri)
- ❌ **Uygulama adı, alt başlık, kısa açıklama, ASO anahtar kelimeleri ve ekran görüntüsü başlıklarında** `Instagram`, `Insta`, `IG`, `Meta` kelimelerini **kesinlikle kullanma**.
- ❌ Instagram'ın resmi kamera simgesini veya birebir turuncu-pembe-mor gradyanlı kimliğini taklit etme.
- ❌ Uygulamada olmayan özellikleri (ör. "otomatik takipten çıkma", "profilime kim baktı", "anlık bildirim", "CSV dışa aktarma") vaat etme.

### Yapılacaklar (Onay Hızlandırıcılar)
- ✅ **Şifresiz & Resmi Veri Dosyası Vurgusu:** *"Zero Password / Zero Login / 100% On-Device ZIP Analysis"* vurgusu hem Apple review ekibinden hızlı onay alır hem de kullanıcı güvenini artırır.
- ✅ **Uzun Açıklamada Uyumluluk İfadesi:** Yalnızca uzun açıklama gövdesinde açıklayıcı biçimde en fazla 1–2 kez *"official Instagram data export (.zip, .json, or .html)"* / *"resmi Instagram veri dışa aktarım dosyası (.zip, .json veya .html)"* olarak geçir.
- ✅ **Zorunlu Yasal Uyarı (Disclaimer):** Her mağaza uzun açıklamasının en altında `Meta Platforms, Inc.` ve `Instagram` ile resmi bağ bulunmadığını belirten yasal uyarı yer almalıdır (`store-metadata.json` içine eksiksiz eklendi).
- ✅ **Gizlilik Formları:**
  - **Apple App Privacy:** `Data Not Collected` (Veri Toplanmıyor).
  - **Google Play Data Safety:** `No data collected / No data shared` (Veri toplanmıyor / paylaşılmıyor).

> [!WARNING]
> **Mevcut `magaza_gorselleri.html` İçin Acil Uyarı (Yayınlayıcı'ya Not):**
> Projede mevcut olan [magaza_gorselleri.html](file:///c:/Users/90536/Desktop/Projeler/Tracklens/magaza_gorselleri.html) dosyasının 104. satırındaki 1024×500 Özellik Grafiği üzerinde doğrudan **"Instagram Takipçi ve Çıkanlar Analizi"** yazısı yer almakta ve butonlarda Instagram tarzı turuncu-mor gradyan kullanılmaktadır. Ayrıca yalnızca 2 adet Türkçe ekran görüntüsü üretmektedir. Yayınlayıcı, mağazaya yüklemeden önce `magaza_gorselleri.html` görsellerini aşağıdaki brief'e göre **EN (varsayılan) + TR** ve telifsiz olarak güncellemelidir.

---

## 2. ASO Anahtar Kelime Stratejisi ve Karakter Limitleri

Ana dil **İngilizce (`en-US`)**, ikinci tam dil **Türkçe (`tr` / `tr-TR`)** olarak kurgulanmıştır.

| Mağaza | Alan | Limit | EN Değer (Özet) | TR Değer (Özet) |
|---|---|---|---|---|
| **Apple App Store** | Name | 30 | `TrackLens: Unfollow Tracker` (27) | `TrackLens: Takipçi Analizi` (26) |
| **Apple App Store** | Subtitle | 30 | `Safe No-Login Follower Audit` (28) | `Şifresiz Unfollow & Takip` (25) |
| **Apple App Store** | Keywords | 100 | `unfollowers,following,fans,...` (95) | `takipten,çıkanlar,geri,...` (97) |
| **Apple App Store** | Promo Text | 170 | `Find who doesn't follow...` (169) | `Şifre vermeden, ban riski...` (164) |
| **Google Play** | Title | 30 | `TrackLens: Unfollow Tracker` (27) | `TrackLens: Takipçi Analizi` (26) |
| **Google Play** | Short Desc | 80 | `Find unfollowers safely...` (75) | `Şifre istemeden, %100...` (74) |
| **Huawei AppGallery** | App Name | 64 | `TrackLens: Unfollow Tracker` (27) | `TrackLens: Takipçi Analizi` (26) |
| **Huawei AppGallery** | Brief Info | 80 | `Find unfollowers safely...` (75) | `Şifre istemeden, %100...` (74) |

### Anahtar Kelime Kümeleri (Telifsiz)
- **EN Birincil:** `unfollow tracker`, `unfollowers`, `not following back`, `follower audit`, `no login`
- **EN İkincil (Güven & Teknik):** `passwordless`, `offline`, `on-device`, `zip export`, `json`, `privacy`, `snapshot compare`, `pending requests`, `mutual followers`, `fans`
- **TR Birincil:** `takipçi analizi`, `geri takip etmeyenler`, `takipten çıkanlar`, `şifresiz unfollow`
- **TR İkincil (Güven & Teknik):** `ban riski yok`, `çevrimdışı`, `cihaz içi`, `zip analiz`, `hayranlar`, `ortak takip`, `bekleyen istekler`, `geçmiş karşılaştırma`

*(Apple kuralı gereği `keywords` alanında `name` ve `subtitle` içindeki kelimeler tekrar edilmemiştir; virgül sonrası boşluk bırakılmamıştır.)*

---

## 3. Mağaza Görsel & Ekran Görüntüsü Brief'i

### Görsel Kimlik ve Renk Paleti (Telif Güvenli)
- **Arka Plan:** Koyu gece/arduvaz tonları (`#090a0f` → `#141721`)
- **Birincil Vurgu:** TrackLens mercan-kırmızı rozet rengi (`#ff2e63` / `#e1306c`) ve güven yeşili (`#2ed573`) — **Instagram'ın sarı-turuncu-mor gökkuşağı gradyanını görsel kapaklarda kullanma**.
- **İkon:** Koyu zemin üzerinde sade profil silueti + kırmızı eksi (`-`) rozeti (v1.4 ikon setiyle birebir uyumlu).
- **Demo Verisi Kuralı:** Ekran görüntülerindeki kullanıcı adları gerçek kişilere ait olmamalı; temiz, jenerik örnek kullanıcı adları kullanılmalı (ör. `alex.mercer_`, `studio.luna`, `creative_hub`, `deneme_hesap`, `atlas.journal`).

### Gerekli Boyutlar
- **Google Play Özellik Grafiği (Feature Graphic):** `1024 × 500 px` (PNG/JPG — EN ve TR versiyon; metinlerde **"Instagram"** geçmemeli!)
- **Google Play & Huawei Telefon Ekran Görüntüleri:** `1080 × 1920 px` (9:16 dikey, en az 5 adet EN + 5 adet TR)
- **Apple App Store (iPhone 6.7" / 6.9"):** `1290 × 2796 px` veya `1320 × 2868 px` (5 adet EN + 5 adet TR; üst/alt %10 güvenli alanda önemli metin olmasın)

### 5 Sahnelik Ekran Görüntüsü Akışı (EN & TR)

#### Sahne 1 (`01-not-following-back`) — Ana Değer Önerisi
- **Gösterilecek Ekran:** `screen-dashboard` (Analiz Paneli + Geri Takip Etmeyenler listesi açık)
- **EN Üst Başlık:** `INSTANT FOLLOWER AUDIT` / **See Who Doesn't Follow You Back** / *Clean dashboard for unfollowers, fans, mutuals, and pending requests*
- **TR Üst Başlık:** `ANINDA TAKİPÇİ ANALİZİ` / **Seni Geri Takip Etmeyenleri Gör** / *Geri dönmeyenler, hayranlar, ortaklar ve bekleyen istekler tek ekranda*

#### Sahne 2 (`02-zero-password-import`) — Güven & Şifresiz Farkı
- **Gösterilecek Ekran:** `screen-import` (ZIP yükleme alanı + 3 güvenlik rozeti: Şifre İstemez / Cihazda İşlenir / Sıfır Ban Riski)
- **EN Üst Başlık:** `100% SAFE • ZERO PASSWORD` / **Your Account Never Leaves Your Hands** / *Import your official export ZIP directly—processed 100% offline on-device*
- **TR Üst Başlık:** `%100 GÜVENLİ • SIFIR ŞİFRE` / **Hesabın Asla Riske Girmez** / *Resmi veri ZIP dosyanı doğrudan yükle; tüm analiz cihazında çevrimdışı yapılır*

#### Sahne 3 (`03-history-compare`) — Elde Tutma Özelliği
- **Gösterilecek Ekran:** `screen-history` (Kaydedilen Geçmiş Kayıtlar + 2 tarih karşılaştırma kutusu: Lost/Takipten Çıkanlar & New/Yeni Gelenler)
- **EN Üst Başlık:** `TIMELINE SNAPSHOTS` / **Compare Dates, Spot Every Change** / *Save local snapshots and see lost or new followers between exports*
- **TR Üst Başlık:** `GEÇMİŞ KAYIT & KIYASLAMA` / **İki Tarih Arasındaki Farkı Bul** / *Anlık kayıtlarını sakla, yeni dosyayla karşılaştırıp çıkanları anında gör*

#### Sahne 4 (`04-smart-filters-tools`) — Pratik Kullanım
- **Gösterilecek Ekran:** `screen-dashboard` üzerinde arama çubuğu dolu, `Silinmiş / Kapatılmış Hesap` etiketi ve `Listeyi Kopyala` / `Profil ↗` butonları vurgulu
- **EN Üst Başlık:** `SEARCH & ONE-TAP TOOLS` / **Filter, Search & Copy in Seconds** / *Spot deleted accounts, search usernames, copy lists & jump to profiles*
- **TR Üst Başlık:** `ARAMA & HIZLI ARAÇLAR` / **Filtrele, Ara ve Tek Tuşla Kopyala** / *Silinmiş hesap tespiti, hızlı arama, liste kopyalama ve profil kısayolu*

#### Sahne 5 (`05-easy-4-step-guide`) — Sürtünmeyi Kaldırma
- **Gösterilecek Ekran:** `screen-guide` (4 adımlı resmi veri indirme rehberi)
- **EN Üst Başlık:** `BUILT-IN 4-STEP GUIDE` / **Ready in 60 Seconds** / *Clear step-by-step instructions for both JSON and HTML export files*
- **TR Üst Başlık:** `YERLEŞİK 4 ADIMLI REHBER` / **1 Dakikada Hazır** / *JSON veya HTML veri dosyasını nasıl indireceğini adım adım gösterir*

---

## 4. Yayın Sonrası Organik Büyüme Notları (P2 Hazırlığı)
- **Ana Konumlandırma:** *"Şifre isteyen uygulamalara veda et: Resmi ZIP dosyanla %100 çevrimdışı takipçi analizi."*
- **Dönüşüm Kancası (Kısa Video / Reels / Shorts):** Hesap çalınma/ban korkusu yaşayan kullanıcılara 15 saniyede "resmi veri indir → ZIP'i seç → geri takip etmeyenleri gör" akışı.
- Canlı Web (Vercel) ve üretim mağaza linkleri (Google Play, App Store, AppGallery) aktifleştiğinde **Pazarlama** sohbeti tarafından tam lansman içerik kiti hazırlanacaktır.
