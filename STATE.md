# Proje Durumu (STATE) — TrackLens

## Özet
- Uygulama: **TrackLens** (`com.tracklens.unfollowtracker` · slug: `tracklens`)
- Teknoloji: Web + Capacitor 7 (Android + iOS) · %100 cihaz içi yerel analiz (`src/index.html`, `build.js`, `dist/`, `android/`, `ios/`)
- Güncel Kod Sürümü: **v1.4 (kod 5)** (imzalı `.aab` + `.apk` derlendi, Google Play Kapalı Beta `alpha` ve Genel Müdürlük'e gönderildi) · Mağazada Canlı Sürüm: **v1.4 (kod 5) Kapalı Beta**
- Web: `https://tracklens-virid.vercel.app` 🟢 (`/privacy` HTTP 200 herkese açık doğrulandı; Vercel + GitHub `RecepBaranDivatyali/tracklens` otomatik yayın bağlı)
- Mağazalar: Google Play Kapalı Beta 🟢 (`https://play.google.com/apps/testing/com.tracklens.unfollowtracker`, v1.4/kod 5 yüklendi) · Apple App Store 🟡 (v1.4 incelemeye gönderildi — Apple ID `6845284730`) · Huawei AppGallery (—) · Portföy APK: v1.4 (3.00 MB) HQ'ya gönderildi 🟢
- Otomasyon: `scripts/build-release.mjs` (`npm run release:android`), yerel `android/keystore.properties` (git-ignored), `.github/workflows/deploy-ios.yml` (Mac'siz iOS CI), Git/GitHub (`RecepBaranDivatyali/tracklens`), Vercel otomatik Web yayını ve TrackLens koyu tema Android splash ekranları hazır.

## Aktif Görev
AKTIF_GOREV: yok
SOHBET_ROLU: yok

## Sohbetler Arası Devir (Kaldığımız Yerler)
- **Geliştirici:** P2 görevi tamamlandı: Geçmiş ekranına karşılaştırmalı SVG zaman serisi grafiği + net değişim KPI kartları eklendi; analiz listesi, geçmiş kayıtları ve karşılaştırma raporları için UTF-8 CSV/TXT dışa aktarma (EN + TR) eklendi; demo modundaki `tracklens_history_v1` anahtar hatası düzeltildi; `node build.js` ile tüm hedefler eşitlendi (21/21 test, SHA-256 eşleşmesi ve `gradlew.bat assembleDebug` yeşil). Yeni sürüm paketi (v1.5 / kod 6) için **Yayınlayıcı**'ya devredildi; açık `[Geliştirme]` maddesi kalmadı.
- **Pazarlama:** v1.4 için Meta/Instagram telif kurallarına uygun EN (varsayılan) + TR `store-metadata.json`, ASO anahtar kelimeleri ve 5 sahnelik görsel brief (`marketing/ASO_VE_GORSEL_BRIEF.md`) tamamlanıp Yayınlayıcı'ya devredildi. Sonraki adım (P1): Imoley Studio ilk tanıtım videosu (EN + TR) ve lansman içerik kiti.
- **Yayınlayıcı:** v1.4 (kod 5) imzalı `.aab` + `.apk` derlendi ve Google Play Kapalı Beta (`alpha`) kanalına yüklendi; Play Console gizlilik linki ve `en-US` vitrini güncellendi; telifsiz EN+TR Play/Huawei (`1080×1920`), iOS (`1206×2622`) ve iPad (`2064×2752`) görselleri üretilip HQ'ya gönderildi; Apple App Store Connect'te v1.4 incelemeye gönderildi (Apple ID `6845284730`). Sıradaki adımlar: Huawei AppGallery ilk kaydını açıp imzalı APK yüklemek, Google Play `tr-TR` vitrini/üretim geçişini ve Apple inceleme onayını takip etmek.

## Bilinen Sorunlar
*(Açık kritik sorun yok.)*

## Son Değişiklikler
- 2026-12-15: **[Geliştirici]** Geçmiş ekranına karşılaştırmalı SVG zaman serisi grafiği + net değişim KPI şeridi, analiz/geçmiş/karşılaştırma için UTF-8 CSV & TXT dışa aktarma (EN + TR) eklendi ve demo modundaki `tracklens_history_v1` anahtar uyumsuzluğu giderildi (`node build.js`, 21/21 test, SHA-256 eşleşmesi ve `gradlew.bat assembleDebug` yeşil).
- 2026-12-11: **[Yayınlayıcı]** Apple Guideline 5.6 reddi için `src/index.html` içine tek dokunuşlu **Try Sample Data (Demo)** modu ve `Info.plist` içine `ITSAppUsesNonExemptEncryption=false` eklendi; `build.js` + `npx cap copy` çalıştırılıp yeni iOS build CI'ya gönderildi.
- 2026-12-10: **[Yayınlayıcı]** iOS 6.3" (`1206×2622`) ve iPad 13" (`2064×2752`) EN+TR ekran görüntüleri üretildi; TrackLens v1.4 Apple App Store Connect'te incelemeye gönderildi (`Apple ID: 6845284730`).
- 2026-12-10: **[Yayınlayıcı]** `RecepBaranDivatyali/tracklens` GitHub Secrets (6 Apple sırrı) eklendi, `deploy-ios.yml` CocoaPods `App.xcworkspace` + `App`-target imzalaması düzeltildi ve v1.4 `.ipa` macOS runner üzerinden App Store Connect'e başarıyla yüklendi (Run `48435132492`).
- 2026-12-10: **[Yayınlayıcı]** `magaza_gorselleri.html` telif riskli `"Instagram"` metninden temizlenip EN+TR 5'er ekran görüntüsü (`1080×1920`) ve 1024×500 özellik grafiği (`marketing/exports/`) dışa aktarıldı; 5 yeni ekran görüntüsü `hq.mjs gonder` ile Genel Müdürlük'e gönderildi.
- 2026-12-10: **[Yayınlayıcı]** Play Console gizlilik politikası linki `https://tracklens-virid.vercel.app/privacy` adresine güncellendi (P0 kapatıldı).
- 2026-12-10: **[Yayınlayıcı]** `android/keystore.properties` kuruldu, `npm run release:android` ile v1.4 (kod 5) imzalı `.aab` (2.85 MB) ve `.apk` (3.00 MB) derlendi; `hq.mjs gonder` ile HQ'ya ve `hq.mjs yayinla` ile Google Play Kapalı Beta (`alpha`) kanalına doğrudan yüklendi.
- 2026-12-10: **[Yayınlayıcı]** Android `splash.png` görselleri koyu TrackLens temasına (`#0E1321` + ikon) güncellendi; `scripts/build-release.mjs` (`npm run release:android`), `.github/workflows/deploy-ios.yml`, `.gitignore` / `.vercelignore` ve GitHub (`RecepBaranDivatyali/tracklens`) + Vercel (`https://tracklens-virid.vercel.app`, `/privacy` HTTP 200) yayını kurulup `hq.mjs gonder` ile Genel Müdürlük'e bildirildi.
- 2026-12-06: **[Geliştirici]** `src/index.html` cihaz dili algılamalı **EN (varsayılan) + TR** standardına geçirildi, Ayarlar ekranına dil seçici eklendi ve sürüm etiketi `TrackLens v1.4` yapıldı; `build.js` Android ve iOS `public/` klasörlerini de otomatik eşitleyecek şekilde güncellendi (23/23 test, SHA-256 eşleşmesi ve `gradlew.bat assembleDebug` yeşil).
- 2026-12-06: **[Pazarlama]** v1.4 için Meta/Instagram telif kurallarına uygun EN (varsayılan) + TR `store-metadata.json`, ASO anahtar kelimeleri ve 5 sahnelik görsel brief (`marketing/ASO_VE_GORSEL_BRIEF.md`) hazırlanıp karakter limitleri ve telif kontrolleri doğrulandı.
