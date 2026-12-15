# Proje Durumu (STATE) — TrackLens

## Özet
- Uygulama: **TrackLens** (`com.tracklens.unfollowtracker` · slug: `tracklens`)
- Teknoloji: Web + Capacitor 7 (Android + iOS) · %100 cihaz içi yerel analiz (`src/index.html`, `build.js`, `dist/`, `android/`, `ios/`)
- Güncel Kod Sürümü: **v1.5 (kod 6)** (imzalı `.aab` + `.apk` derlendi; Web/Vercel, Google Play Kapalı Beta `alpha`, iOS App Store Connect CI ve Genel Müdürlük'e gönderildi) · Mağazada Canlı Sürüm: **v1.5 (kod 6) Kapalı Beta**
- Web: `https://tracklens-virid.vercel.app` 🟢 (v1.5 canlı, `/privacy` HTTP 200)
- Mağazalar: Google Play Kapalı Beta 🟢 (`https://play.google.com/apps/testing/com.tracklens.unfollowtracker`, v1.5/kod 6 yüklendi) · Apple App Store 🟡 (v1.5 `.ipa` CI ile App Store Connect'e yüklendi — Apple ID `6845284730`) · Huawei AppGallery (—) · Portföy APK: v1.5 (3.01 MB) HQ'ya gönderildi 🟢
- Otomasyon: `scripts/build-release.mjs` (`npm run release:android`), yerel `android/keystore.properties` (git-ignored), `.github/workflows/deploy-ios.yml` (Mac'siz iOS CI), Git/GitHub (`RecepBaranDivatyali/tracklens`), Vercel otomatik Web yayını ve TrackLens koyu tema Android splash ekranları hazır.

## Aktif Görev
AKTIF_GOREV: yok
SOHBET_ROLU: yok

## Sohbetler Arası Devir (Kaldığımız Yerler)
- **Geliştirici:** P2 görevi tamamlandı: Geçmiş ekranına karşılaştırmalı SVG zaman serisi grafiği + net değişim KPI kartları eklendi; analiz listesi, geçmiş kayıtları ve karşılaştırma raporları için UTF-8 CSV/TXT dışa aktarma (EN + TR) eklendi; demo modundaki `tracklens_history_v1` anahtar hatası düzeltildi; `node build.js` ile tüm hedefler eşitlendi (21/21 test, SHA-256 eşleşmesi ve `gradlew.bat assembleDebug` yeşil). Yeni sürüm paketi (v1.5 / kod 6) için **Yayınlayıcı**'ya devredildi; açık `[Geliştirme]` maddesi kalmadı.
- **Pazarlama:** v1.5 **Bölüm 4 / Episode 4** tanıtım videoları (`pazarlama-ciktilari/tracklens-video-tr-final.mp4` ve `tracklens-video-en-final.mp4`, `.gitignore`lu), 6 Imoley Studio hesabı için kapalı test + fikir toplama paylaşım metinleri, `r/AndroidClosedTesting` şablonu ve isteğe bağlı ElevenLabs ses takas betiği (`swap-elevenlabs-voice.mjs`) tamamlandı. Sonraki adım (P2): Üretim mağaza linkleri açılınca tam lansman kiti (ve istenirse ElevenLabs MP3 takası).
- **Yayınlayıcı:** **v1.5 (kod 6)** tüm aktif platformlara çıkarıldı: Web/Vercel (`https://tracklens-virid.vercel.app`), Google Play Kapalı Beta (`alpha`, kod 6), iOS App Store Connect (`deploy-ios.yml` Run `49562749338` ✅) ve Genel Müdürlük (`hq.mjs gonder`, APK 3.01 MB). Sıradaki adımlar: App Store Connect'te v1.5 build'ini seçip incelemeye göndermek, Huawei AppGallery ilk kaydını açmak ve Google Play üretim geçişini takip etmek.

## Bilinen Sorunlar
*(Açık kritik sorun yok.)*

## Son Değişiklikler
- 2026-12-15: **[Pazarlama]** Imoley Studio **Vibe Coding Diary · Episode 4 / Günlüğü · Bölüm 4** EN (`31.4s`) + TR (`34.8s`) tanıtım videoları canlı v1.5 ekran kayıtlarıyla `pazarlama-ciktilari/` içine üretildi; 6 hesap paylaşım metinleri, kapalı test / `r/AndroidClosedTesting` rehberi ve ElevenLabs ses takas betiği (`swap-elevenlabs-voice.mjs`) eklendi, `.gitignore`'a `pazarlama-ciktilari/` işlendi.
- 2026-12-15: **[Yayınlayıcı]** **v1.5 (kod 6)** Web (Vercel), Google Play Kapalı Beta (`alpha`, AAB 2.86 MB), iOS App Store Connect (`deploy-ios.yml` Run `49562749338`) ve Genel Müdürlük'e (`hq.mjs gonder`, APK 3.01 MB) yayınlandı.
- 2026-12-15: **[Geliştirici]** Geçmiş ekranına karşılaştırmalı SVG zaman serisi grafiği + net değişim KPI şeridi, analiz/geçmiş/karşılaştırma için UTF-8 CSV & TXT dışa aktarma (EN + TR) eklendi ve demo modundaki `tracklens_history_v1` anahtar uyumsuzluğu giderildi (`node build.js`, 21/21 test, SHA-256 eşleşmesi ve `gradlew.bat assembleDebug` yeşil).
- 2026-12-11: **[Yayınlayıcı]** Apple Guideline 5.6 reddi için `src/index.html` içine tek dokunuşlu **Try Sample Data (Demo)** modu ve `Info.plist` içine `ITSAppUsesNonExemptEncryption=false` eklendi; `build.js` + `npx cap copy` çalıştırılıp yeni iOS build CI'ya gönderildi.
- 2026-12-10: **[Yayınlayıcı]** iOS 6.3" (`1206×2622`) ve iPad 13" (`2064×2752`) EN+TR ekran görüntüleri üretildi; TrackLens v1.4 Apple App Store Connect'te incelemeye gönderildi (`Apple ID: 6845284730`).
- 2026-12-10: **[Yayınlayıcı]** `RecepBaranDivatyali/tracklens` GitHub Secrets (6 Apple sırrı) eklendi, `deploy-ios.yml` CocoaPods `App.xcworkspace` + `App`-target imzalaması düzeltildi ve v1.4 `.ipa` macOS runner üzerinden App Store Connect'e başarıyla yüklendi (Run `48435132492`).
- 2026-12-10: **[Yayınlayıcı]** `magaza_gorselleri.html` telif riskli `"Instagram"` metninden temizlenip EN+TR 5'er ekran görüntüsü (`1080×1920`) ve 1024×500 özellik grafiği (`marketing/exports/`) dışa aktarıldı; 5 yeni ekran görüntüsü `hq.mjs gonder` ile Genel Müdürlük'e gönderildi.
- 2026-12-10: **[Yayınlayıcı]** Play Console gizlilik politikası linki `https://tracklens-virid.vercel.app/privacy` adresine güncellendi (P0 kapatıldı).
- 2026-12-10: **[Yayınlayıcı]** `android/keystore.properties` kuruldu, `npm run release:android` ile v1.4 (kod 5) imzalı `.aab` (2.85 MB) ve `.apk` (3.00 MB) derlendi; `hq.mjs gonder` ile HQ'ya ve `hq.mjs yayinla` ile Google Play Kapalı Beta (`alpha`) kanalına doğrudan yüklendi.
- 2026-12-10: **[Yayınlayıcı]** Android `splash.png` görselleri koyu TrackLens temasına (`#0E1321` + ikon) güncellendi; `scripts/build-release.mjs` (`npm run release:android`), `.github/workflows/deploy-ios.yml`, `.gitignore` / `.vercelignore` ve GitHub (`RecepBaranDivatyali/tracklens`) + Vercel (`https://tracklens-virid.vercel.app`, `/privacy` HTTP 200) yayını kurulup `hq.mjs gonder` ile Genel Müdürlük'e bildirildi.
