# Proje Durumu (STATE) — TrackLens

## Özet
- Uygulama: **TrackLens** (`com.tracklens.unfollowtracker` · slug: `tracklens`)
- Teknoloji: Web + Capacitor 7 (Android + iOS) · %100 cihaz içi yerel analiz (`src/index.html`, `build.js`, `dist/`, `android/`, `ios/`)
- Güncel Kod Sürümü: **v1.4 (kod 5)** (yerelde hazır, 25/25 test ve `gradlew assembleDebug` yeşil; henüz imzalı release alınıp mağazaya yüklenmedi) · Mağazada Canlı Sürüm: **v1.3 (kod 4) Kapalı Beta**
- Web: `vercel.json`, `privacy-policy.html` ve `dist/privacy.html` hazır; henüz canlı Vercel URL'si bağlı değil (Play Console'daki eski `sites.google.com/view/tracklens-privacy-policy` linki Google girişine yönlendiriyor)
- Mağazalar: Google Play Kapalı Beta 🟢 (`https://play.google.com/apps/testing/com.tracklens.unfollowtracker`) · Apple App Store (—) · Huawei AppGallery (—) · Portföy APK: Henüz HQ'ya gönderilmedi
- Otomasyon: `android/app/build.gradle` `keystore.properties` bloğu, `android/keystore.properties.example` ve `android/gradle.properties` (`jbr-21.0.11`) hazır; eksikler: yerel `android/keystore.properties`, `.git`/GitHub deposu, `.github/workflows/deploy-ios.yml` ve Vercel bağlantısı

## Aktif Görev
AKTIF_GOREV: v1.4 (kod 5) yayın ve otomasyon kurulumu
SOHBET_ROLU: Yayınlayıcı
- [ ] Android splash ekranlarını TrackLens koyu temasına güncelle ve tek komutla imzalı release `.aab` + `.apk` otomasyonunu kur
- [ ] `android/keystore.properties` ile v1.4 (kod 5) imzalı `.aab` + `.apk` derle
- [ ] `.gitignore` güvenliğini tamamla, GitHub deposu aç ve Mac'siz `.github/workflows/deploy-ios.yml` kur
- [ ] Vercel canlı Web + `/privacy` yayınını yap ve Play Console gizlilik linki tarifini ver
- [ ] `hq.mjs gonder` ve `hq.mjs yayin-talep` ile Genel Müdürlük'e bildir

## Sohbetler Arası Devir (Kaldığımız Yerler)
- **Geliştirici:** v1.4 (kod 5) geliştirme ve i18n işleri tamamlandı (`src/index.html` varsayılan **EN** + cihaz dili algılamalı **TR**, Ayarlar ekranında dil seçici ve `TrackLens v1.4` etiketi, `build.js` ile `dist/`, kök `index.html`, `android/` ve `ios/` `public/` eşitlemesi; 23/23 otomatik test + SHA-256 eşleşmesi + `gradlew.bat assembleDebug` yeşil). Sürüm **Yayınlayıcı**'ya devredildi; sonraki geliştirme adımı P2'deki karşılaştırmalı zaman serisi / geçmiş rapor grafikleri ve CSV/TXT dışa aktarma özelliğidir.
- **Pazarlama:** v1.4 için Meta/Instagram telif kurallarına uygun EN (varsayılan) + TR `store-metadata.json`, ASO anahtar kelimeleri ve 5 sahnelik görsel brief (`marketing/ASO_VE_GORSEL_BRIEF.md`) tamamlanıp Yayınlayıcı'ya devredildi. Sonraki adım (P2): Canlı Web + mağaza linkleri çıkınca lansman/sosyal medya tanıtım kiti.
- **Yayınlayıcı:** Hem Pazarlama çıktıları (`store-metadata.json` ve `marketing/ASO_VE_GORSEL_BRIEF.md`) hem de Geliştirici v1.4 (kod 5) çift dilli ve senkronize kod paketi hazır. Sıradaki adım: yerel `android/keystore.properties` ile imzalı release `.aab` + `.apk` (v1.4 / kod 5) derleme, `magaza_gorselleri.html` içindeki `"Instagram"` telif riskini temizleyip EN+TR 5'er görsel üretme, Vercel canlı Web + `/privacy` yayını (Play Console gizlilik linkini güncelleme), Git/GitHub + `.github/workflows/deploy-ios.yml`, `hq.mjs gonder` + `hq.mjs yayin-talep` ve ardından AppGallery / App Store ilk kurulumları.

## Bilinen Sorunlar
- `magaza_gorselleri.html` 1024×500 özellik grafiğinde telif riskli `"Instagram Takipçi ve Çıkanlar Analizi"` metni bulunuyor ve yalnızca 2 TR ekran görüntüsü üretiyor; Yayınlayıcı tarafından `marketing/ASO_VE_GORSEL_BRIEF.md` doğrultusunda yenilenmeli.
- Play Console'da kayıtlı `sites.google.com/view/tracklens-privacy-policy` linki Google girişine yönlendiriyor; Vercel canlı `/privacy` linkiyle değiştirilmeli.
- Klasörde henüz `.git` deposu, yerel `android/keystore.properties` ve `.github/workflows/deploy-ios.yml` yok.
- Portföy sitesinde henüz doğrudan indirilebilir APK ve canlı Web URL'si bağlı değil.

## Son Değişiklikler
- 2026-12-06: **[Geliştirici]** `src/index.html` cihaz dili algılamalı **EN (varsayılan) + TR** standardına geçirildi, Ayarlar ekranına dil seçici eklendi ve sürüm etiketi `TrackLens v1.4` yapıldı; `build.js` Android ve iOS `public/` klasörlerini de otomatik eşitleyecek şekilde güncellendi (23/23 test, SHA-256 eşleşmesi ve `gradlew.bat assembleDebug` yeşil).
- 2026-12-06: **[Pazarlama]** v1.4 için Meta/Instagram telif kurallarına uygun EN (varsayılan) + TR `store-metadata.json`, ASO anahtar kelimeleri ve 5 sahnelik görsel brief (`marketing/ASO_VE_GORSEL_BRIEF.md`) hazırlanıp karakter limitleri ve telif kontrolleri doğrulandı.
- 2026-12-06: 3 sohbet (Geliştirici / Pazarlama / Yayınlayıcı) kurulumu öncesi `STATE.md` ve `BACKLOG.md` v1.4 (kod 5) gerçek durumuyla eşitlendi.
- 2026-12-05: Üç sohbet kural kitapçığı (`AGENTS.md`), `STATE.md` ve `BACKLOG.md` standardı kuruldu.
- 2026-12-02: TrackLens v1.3 (kod 4) kapalı beta bilgileri Genel Müdürlük portföyüne işlendi.
- 2026-11-21: v1.4 (kod 5) kapsamlı denetim ve onarımlar tamamlandı (`drawable-v24`/mipmap/iOS 1024×1024 RGB ikonları, JDK 21 `gradle.properties`, 25/25 senaryo testi, `privacy-policy.html`, `dist/privacy.html`, `vercel.json`, `keystore.properties.example`).
