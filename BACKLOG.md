# Yapılacaklar (BACKLOG) — TrackLens

Öncelik: **P0** acil/kırık · **P1** önemli · **P2** iyileştirme · Rol etiketi: `[Geliştirme]` `[Pazarlama]` `[Yayınlama]`.
Biten maddeyi `[x]` yapıp `STATE.md` → Son Değişiklikler'e taşı, sonra buradan sil.

## P0
*(Açık P0 işi yok.)*

## P1
- [ ] `[Pazarlama]` **Kapalı Test İçin Topluluk Odaklı İçerik ("TrackLens için ne eklemeliyim?"):** Google Play kapalı testte 12 testçiyi 14 gün kesintisiz doldurmak için, "yayında" duyuru videosu yerine **fikir/geri bildirim toplayan** içerikler üret (Imoley Studio 6 hesabı, EN + TR, Vibe Coding Diary / Günlüğü formatında). Kurgu: oyun/uygulamadan 10-15 sn gerçek ekran kaydı + "Sence bunu ne yapsın / ne eksik? Yorumlara yaz, en iyi fikri ekleyeyim" sorusu. Kapanışta CTA: "Denemek istersen kapalı test linki profilde" (bio: `https://baranimoley-projeler.vercel.app/?lang=en` / `?lang=tr`). Not: testçiler önce `play.google.com/apps/testing/<paket>` linkinden **"Test kullanıcısı ol"** demeli, sonra indirmeli. Ek kanallar: karşılıklı test toplulukları (örn. r/AndroidClosedTesting), spam yapmadan. Gelen fikirleri `BACKLOG.md`'ye `[Geliştirme]` olarak devret.
- [ ] `[Pazarlama]` **Imoley Studio İlk Tanıtım Videosu (EN + TR):** 6 resmi hesap (`@imoleystudio` EN / `@imoleystudiotr` TR — YouTube, Instagram, TikTok) için Roamo (`Gezgin\pazarlama-ciktilari\roamo-tiktok-*-final.mp4`) ile aynı **`Vibe Coding Diary · Episode N` / `Vibe Coding Günlüğü · Bölüm N`** formatında (9:16 dikey, 24–30 sn, koyu grid + canlı ekran kayıtlı 3B cihaz + nöral seslendirme + kısık müzik, filigransız) ilk tanıtım videolarını `.gitignore`lu `pazarlama-ciktilari/` klasörüne üret (`HQ-PROTOKOL.md` Bölüm 10).
- [ ] `[Yayınlama]` Huawei AppGallery ilk mağaza kaydını oluşturup imzalı v1.5 APK'yı yükle (`proje.json` → `yayin.huawei.appId` ekle).
- [ ] `[Yayınlama]` Google Play kapalı beta → üretim geçişini ve Apple App Store (`6845284730`) inceleme onayını takip edip canlı linkleri `hq.mjs gonder` ile Genel Müdürlük'e bildir.

## P2
- [ ] `[Pazarlama]` Canlı Web ve üretim mağaza linkleri hazır olunca gizlilik/şifresiz odaklı lansman içerik kiti (kısa video senaryosu, Reddit/X/portföy paylaşım metinleri) hazırla.
