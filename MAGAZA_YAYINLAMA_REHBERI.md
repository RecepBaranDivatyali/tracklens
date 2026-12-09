# 🚀 TrackLens - Google Play, App Store ve Huawei AppGallery Yayınlama Rehberi

Bu proje, tek bir modern kod tabanından **Google Play**, **Apple App Store** ve **Huawei AppGallery** için mağazaya hazır hale getirilmiş tam bir hibrit mobil uygulamadır.

---

## 📱 1. Uygulamanın Teknik Mimarisi

* **Framework:** Capacitor 7 (Resmi Ionic / Native Bridge)
* **Paket Adı (Package Name / Bundle ID):** `com.tracklens.unfollowtracker`
* **Çıktılar:**
  * Android: `android/` (Android Studio projesi -> AAB / APK)
  * iOS: `ios/App/` (Xcode projesi -> IPA)
* **Sunucu / Veri Bağımsızlığı:** Uygulama %100 çevrimdışı (offline) çalışır. Sıfır sunucu, sıfır veri toplama. Bu sayede Apple App Privacy ve Google Data Safety formlarından **tek seferde onay** alır.

---

## ⚠️ 2. Mağaza Retlerini Önlemek İçin 3 Altın Kural

Google, Apple ve Huawei'nin Instagram ile ilgili en katı olduğu konular:

1. **İsimlendirme (Telif Kuralı):**
   * ❌ **Yasak:** "Instagram Takipçi Analizi", "InstaTracker", "Instagram Unfollowers"
   * ✅ **Doğru:** "TrackLens: Takipçi Analizi", "TrackLens - Unfollow Tracker", "Analiz Lens: Güvenli Takipçi"
2. **Logo ve Görseller:**
   * Instagram'ın resmi kamera simgesini veya doğrudan pembe-mor gradyanını birebir kopyalamayın. Kendi radar/büyüteç temanızı kullanın.
3. **Zorunlu Yasal Açıklama (Disclaimer):**
   * Mağaza açıklamanızın en altına mutlaka şunu ekleyin:
   > *"Yasal Uyarı: TrackLens bağımsız bir yardımcı araçtır. Meta Platforms, Inc. veya Instagram ile hiçbir resmi bağı, ortaklığı veya sponsorluğu bulunmamaktadır."*

---

## 🤖 3. Google Play Store'a Yükleme Adımları

### Adım 1: Android Projesini Derleme
1. Proje ana dizininde:
   ```bash
   node build.js
   npx cap sync
   ```
2. Android Studio'yu açın:
   ```bash
   npx cap open android
   ```
3. Android Studio'da **Build > Generate Signed Bundle / APK** menüsüne girin.
4. **Android App Bundle (.aab)** seçeneğini seçin.
5. Yeni bir Keystore (imza anahtarı) oluşturun ve kaydedin.
6. `release` modunda `.aab` dosyanızı üretin (`android/app/release/app-release.aab`).

### Adım 2: Google Play Console İşlemleri
* **Uygulama Oluştur:** Başlık olarak örn: `TrackLens: Güvenli Takip Analizi`.
* **Veri Güvenliği (Data Safety):**
  * Soru: "Uygulamanız herhangi bir kullanıcı verisi topluyor veya paylaşıyor mu?"
  * Cevap: **HAYIR (No)**. Çünkü tüm analiz tamamen cihazın yerel belleğinde yapılıyor.
* **Hedef Kitle:** 13+ yaş.
* **Üretim / Test:** Ürettiğiniz `.aab` dosyasını yükleyin ve incelemeye gönderin.

---

## 🍎 4. Apple App Store'a Yükleme Adımları

*(Not: Apple için bir Mac bilgisayar veya Mac bulut sunucusu gereklidir.)*

### Adım 1: iOS Projesini Açma
1. Mac terminalinde:
   ```bash
   npx cap sync
   npx cap open ios
   ```
2. Xcode açılacaktır. 
3. **Signing & Capabilities** sekmesinden kendi Apple Developer Team hesabınızı seçin.
4. Üst menüden hedef cihazı **Any iOS Device (arm64)** yapın.
5. **Product > Archive** deyin.
6. Arşiv tamamlandığında **Distribute App > App Store Connect** seçeneğiyle doğrudan mağazaya yükleyin.

### Adım 2: App Store Connect İşlemleri
* **App Privacy (Uygulama Gizliliği):**
  * "Veri Toplanmıyor" (Data Not Collected) seçeneğini işaretleyin.
* **Açıklama & Ekran Görüntüleri:**
  * "Şifre gerektirmez, Instagram resmi veri dosyasını analiz eder" vurgusunu öne çıkarın (Apple review ekibi şifresiz sistemleri çok sever ve hızlı onaylar).
* İncelemeye gönderin.

---

## 🌐 5. Huawei AppGallery'ye Yükleme Adımları

Huawei cihazlarda Google Play Hizmetleri (GMS) bulunmadığı için özel dikkat gerekir; **ancak bu uygulama sıfır GMS bağımlılığıyla tasarlandığı için Huawei'de %100 sorunsuz çalışır.**

### Adım 1: APK / AAB Üretimi
1. Android Studio'da **Build > Generate Signed Bundle / APK** menüsünden **APK** veya **AAB** seçin.
2. Release imzalı APK'nızı oluşturun.

### Adım 2: AppGallery Connect İşlemleri
1. [developer.huawei.com](https://developer.huawei.com) adresine gidin.
2. **My Apps > New App** deyin.
3. Uygulama adı ve dilini seçin.
4. **App Information:** Gizlilik politikası linkinizi ve mağaza açıklamalarını girin.
5. **Manage App Packages:** Ürettiğiniz Release APK veya AAB dosyasını yükleyin.
6. Huawei otomatik uyumluluk testini başlatacaktır. GMS bağımlılığı olmadığı için test doğrudan yeşil onay alacaktır.
7. İncelemeye gönderin.

---

## 🛠️ Hızlı Komutlar Özeti

| Komut | Açıklama |
|---|---|
| `node build.js` | Web kaynaklarını derler (`dist/` klasörü) |
| `npx cap sync` | Değişiklikleri hem Android hem iOS projelerine eşitler |
| `npx cap open android` | Android Studio projesini açar |
| `npx cap open ios` | Xcode projesini açar |
