# Instagram Takipçi Analiz Aracı - Kullanım Kılavuzu

Bu araç, şifrenizi girmeden ve hesabınızı Instagram engellerine maruz bırakmadan, **seni geri takip etmeyenleri** güvenle bulmanızı sağlar.

---

### Adım 1: Instagram'dan JSON Dosyalarını İndirme (1-2 Dakika)

1. Instagram uygulamasında profilinize girin ve sağ üstteki **üç çizgiye (Menü)** basın.
2. **Hesaplar Merkezi** > **Bilgilerin ve İzinlerin** > **Bilgilerini İndir** bölümüne gidin.
3. **Bilgi İndir veya Aktar** butonuna basın.
4. **"Bazı Bilgilerini Seç"** seçeneğini işaretleyin.
5. Listeden sadece **"Takipçiler ve Takip Edilenler"** kutucuğunu seçip İleri deyin.
6. **"Cihaza İndir"** deyin.
7. Açılan ekranda:
   - **Tarih Aralığı:** `Tüm Zamanlar` (Önemli!)
   - **Biçim:** `JSON` (Kesinlikle HTML değil, JSON seçin!)
8. **Talep Oluştur** butonuna basın. Birkaç dakika içinde Instagram bildirim/mail gönderir ve ZIP dosyasını indirmenizi sağlar.

---

### Adım 2: Analizi Yapma (2 Kolay Yol)

#### 1. Yol (En Pratiği - Görsel Web Arayüzü):
* Klasördeki [index.html](file:///c:/Users/90536/Desktop/PROJELERİM/İnsta takipçi/index.html) dosyasına çift tıklayın (tarayıcınızda açılır).
* İndirdiğiniz ZIP'in içindeki:
  * `followers_1.json` dosyasını 1. kutuya sürükleyin.
  * `following.json` dosyasını 2. kutuya sürükleyin.
* Anında tüm istatistikler, seni geri takip etmeyenler ve profillerine direkt giden butonlar listelenecektir.

#### 2. Yol (Terminal / Python):
* ZIP içinden çıkan `followers_1.json` ve `following.json` dosyalarını bu klasöre atın.
* [analiz.py](file:///c:/Users/90536/Desktop/PROJELERİM/İnsta takipçi/analiz.py) dosyasını çalıştırın:
  ```bash
  python analiz.py
  ```
* Sonuçlar ekrana gelir ve `geri_takip_etmeyenler.txt` dosyası oluşturulur.
