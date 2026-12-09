# Yapılacaklar (BACKLOG) — TrackLens

Öncelik: **P0** acil/kırık · **P1** önemli · **P2** iyileştirme · Rol etiketi: `[Geliştirme]` `[Pazarlama]` `[Yayınlama]`.
Biten maddeyi `[x]` yapıp `STATE.md` → Son Değişiklikler'e taşı, sonra buradan sil.

## P0
- [ ] `[Yayınlama]` Play Console'daki eski gizlilik politikası linkini (`sites.google.com/view/tracklens-privacy-policy`) canlı **`https://tracklens-virid.vercel.app/privacy`** adresiyle değiştir (tık-tık tarif kullanıcıya verildi).

## P1
- [ ] `[Pazarlama]` **Imoley Studio İlk Tanıtım Videosu (EN + TR):** 6 resmi hesap (`@imoleystudio` EN / `@imoleystudiotr` TR — YouTube, Instagram, TikTok) için Roamo (`Gezgin\pazarlama-ciktilari\roamo-tiktok-*-final.mp4`) ile aynı **`Vibe Coding Diary · Episode N` / `Vibe Coding Günlüğü · Bölüm N`** formatında (9:16 dikey, 24–30 sn, koyu grid + canlı ekran kayıtlı 3B cihaz + nöral seslendirme + kısık müzik, filigransız) ilk tanıtım videolarını `.gitignore`lu `pazarlama-ciktilari/` klasörüne üret (`HQ-PROTOKOL.md` Bölüm 10).
- [ ] `[Yayınlama]` `store-metadata.json` metinlerini Play Console / App Store Connect / AppGallery'ye işle ve `marketing/ASO_VE_GORSEL_BRIEF.md` doğrultusunda `magaza_gorselleri.html` içindeki `"Instagram"` telif riskini temizleyip EN + TR 5'er ekran görüntüsü ile 1024×500 özellik grafiğini üret.
- [ ] `[Yayınlama]` Yerel `android/keystore.properties` (git-ignored) şifresini girip `npm run release:android` ile imzalı release `.aab` + `.apk` (v1.4 / kod 5 — yeni ikon + koyu splash + tüm düzeltmeler) derle, ardından `hq.mjs gonder` (APK) ve `hq.mjs yayinla` ile mağazalara gönder.
- [ ] `[Yayınlama]` Kapalı beta sonrası Google Play üretim geçişini takip et; Huawei AppGallery ve Apple App Store ilk mağaza kayıtlarını + GitHub Secrets (`deploy-ios.yml`) kurulumunu tamamla.

## P2
- [ ] `[Geliştirme]` Karşılaştırmalı zaman serisi / geçmiş rapor grafikleri ve CSV/TXT dışa aktarma.
- [ ] `[Pazarlama]` Canlı Web ve üretim mağaza linkleri hazır olunca gizlilik/şifresiz odaklı lansman içerik kiti (kısa video senaryosu, Reddit/X/portföy paylaşım metinleri) hazırla.
