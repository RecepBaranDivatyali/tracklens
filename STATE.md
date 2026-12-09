# Proje Durumu (STATE) — TrackLens

## Özet
- Uygulama: **TrackLens** (`com.tracklens.unfollowtracker` · slug: `tracklens`)
- Teknoloji: Web + Capacitor 7 (Android + iOS) · %100 cihaz içi yerel analiz (`src/index.html`, `build.js`, `dist/`, `android/`, `ios/`)
- Güncel Kod Sürümü: **v1.4 (kod 5)** (yerelde hazır, 25/25 test ve `gradlew assembleDebug` yeşil; henüz imzalı release alınıp mağazaya yüklenmedi) · Mağazada Canlı Sürüm: **v1.3 (kod 4) Kapalı Beta**
- Web: `https://tracklens-virid.vercel.app` 🟢 (`/privacy` HTTP 200 herkese açık doğrulandı; Vercel + GitHub `RecepBaranDivatyali/tracklens` otomatik yayın bağlı)
- Mağazalar: Google Play Kapalı Beta 🟢 (`https://play.google.com/apps/testing/com.tracklens.unfollowtracker`) · Apple App Store (—) · Huawei AppGallery (—) · Portföy APK: v1.4 imzalı release bekleniyor
- Otomasyon: `scripts/build-release.mjs` (`npm run release:android`), `.github/workflows/deploy-ios.yml` (Mac'siz iOS CI), Git/GitHub (`RecepBaranDivatyali/tracklens`), Vercel otomatik Web yayını ve TrackLens koyu tema Android splash ekranları hazır; eksik: yerel `android/keystore.properties` (şifre girişi bekleniyor)

## Aktif Görev
AKTIF_GOREV: yok
SOHBET_ROLU: yok

## Sohbetler Arası Devir (Kaldığımız Yerler)
- **Geliştirici:** v1.4 (kod 5) geliştirme ve i18n işleri tamamlandı (`src/index.html` varsayılan **EN** + cihaz dili algılamalı **TR**, Ayarlar ekranında dil seçici ve `TrackLens v1.4` etiketi, `build.js` ile `dist/`, kök `index.html`, `android/` ve `ios/` `public/` eşitlemesi; 23/23 otomatik test + SHA-256 eşleşmesi + `gradlew.bat assembleDebug` yeşil). Sürüm **Yayınlayıcı**'ya devredildi; sonraki geliştirme adımı P2'deki karşılaştırmalı zaman serisi / geçmiş rapor grafikleri ve CSV/TXT dışa aktarma özelliğidir.
- **Pazarlama:** v1.4 için Meta/Instagram telif kurallarına uygun EN (varsayılan) + TR `store-metadata.json`, ASO anahtar kelimeleri ve 5 sahnelik görsel brief (`marketing/ASO_VE_GORSEL_BRIEF.md`) tamamlanıp Yayınlayıcı'ya devredildi. Sonraki adım (P1): Imoley Studio ilk tanıtım videosu (EN + TR) ve lansman içerik kiti.
- **Yayınlayıcı:** GitHub (`RecepBaranDivatyali/tracklens`), Vercel canlı Web + `/privacy` (`https://tracklens-virid.vercel.app/privacy`), koyu tema Android splash ekranları, tek komutlu Android release betiği (`npm run release:android`), `.github/workflows/deploy-ios.yml` ve HQ Web/logo/EN+TR güncellemesi tamamlandı. Sıradaki adım: kullanıcı `android/keystore.properties` şifresini girince `npm run release:android` ile imzalı v1.4 (kod 5) `.aab` + `.apk` derlemek, Play Console'daki gizlilik linkini güncellemek, telifsiz EN+TR ekran görüntülerini üretmek ve `hq.mjs gonder` + `hq.mjs yayinla` ile mağazalara göndermek.

## Bilinen Sorunlar
- Play Console'daki canlı v1.3 (kod 4) paketinde varsayılan Capacitor ikonu kaldığı için telefona inince uygulama ikonu görünmüyor; v1.4 (kod 5) imzalı `.aab` yüklendiğinde düzelecek.
- `magaza_gorselleri.html` 1024×500 özellik grafiğinde telif riskli `"Instagram Takipçi ve Çıkanlar Analizi"` metni bulunuyor ve yalnızca 2 TR ekran görüntüsü üretiyor; Yayınlayıcı tarafından `marketing/ASO_VE_GORSEL_BRIEF.md` doğrultusunda yenilenmeli.
- Play Console'da kayıtlı `sites.google.com/view/tracklens-privacy-policy` linki Google girişine yönlendiriyor; canlı `https://tracklens-virid.vercel.app/privacy` adresiyle değiştirilmeli.
- Yerel `android/keystore.properties` dosyası (şifreler) henüz oluşturulmadı; tek komutlu release derlemesi için gerekli.
- Portföy sitesinde henüz doğrudan indirilebilir v1.4 APK bağlı değil.

## Son Değişiklikler
- 2026-12-10: **[Yayınlayıcı]** Android `splash.png` görselleri koyu TrackLens temasına (`#0E1321` + ikon) güncellendi; `scripts/build-release.mjs` (`npm run release:android`), `.github/workflows/deploy-ios.yml`, `.gitignore` / `.vercelignore` ve GitHub (`RecepBaranDivatyali/tracklens`) + Vercel (`https://tracklens-virid.vercel.app`, `/privacy` HTTP 200) yayını kurulup `hq.mjs gonder` ile Genel Müdürlük'e bildirildi.
- 2026-12-06: **[Geliştirici]** `src/index.html` cihaz dili algılamalı **EN (varsayılan) + TR** standardına geçirildi, Ayarlar ekranına dil seçici eklendi ve sürüm etiketi `TrackLens v1.4` yapıldı; `build.js` Android ve iOS `public/` klasörlerini de otomatik eşitleyecek şekilde güncellendi (23/23 test, SHA-256 eşleşmesi ve `gradlew.bat assembleDebug` yeşil).
- 2026-12-06: **[Pazarlama]** v1.4 için Meta/Instagram telif kurallarına uygun EN (varsayılan) + TR `store-metadata.json`, ASO anahtar kelimeleri ve 5 sahnelik görsel brief (`marketing/ASO_VE_GORSEL_BRIEF.md`) hazırlanıp karakter limitleri ve telif kontrolleri doğrulandı.
- 2026-12-06: 3 sohbet (Geliştirici / Pazarlama / Yayınlayıcı) kurulumu öncesi `STATE.md` ve `BACKLOG.md` v1.4 (kod 5) gerçek durumuyla eşitlendi.
- 2026-12-05: Üç sohbet kural kitapçığı (`AGENTS.md`), `STATE.md` ve `BACKLOG.md` standardı kuruldu.
- 2026-12-02: TrackLens v1.3 (kod 4) kapalı beta bilgileri Genel Müdürlük portföyüne işlendi.
- 2026-11-21: v1.4 (kod 5) kapsamlı denetim ve onarımlar tamamlandı (`drawable-v24`/mipmap/iOS 1024×1024 RGB ikonları, JDK 21 `gradle.properties`, 25/25 senaryo testi, `privacy-policy.html`, `dist/privacy.html`, `vercel.json`, `keystore.properties.example`).
