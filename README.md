# Quiz Mountain — Ana Sayfa

Eski (PLAYINGO) ana sayfa tasarımının **birebir aynı iskeleti**; yalnızca **renkler**, **marka** ve **oyun isimleri** Quiz Mountain'a uyarlandı.

## Ne değişti, ne aynı kaldı?

### Aynı kalan (birebir korundu)
- Header düzeni: solda wordmark, ortada nav (Home / Games / About, altında yeşil çizgi), sağda avatar + Play Now
- Hero: 2 satırlık başlık ("English is better / when you play."), iki satır açıklama, iki pill buton (Explore Games / How It Works), sağda knight illüstrasyonu
- "Pick Your Next Challenge" başlığı + alt yazı + sağda "View All Games"
- 3'lü oyun kartı ızgarası (görsel + başlık + açıklama + tam genişlik yeşil play butonu)
- 3 sütunlu özellik şeridi (Quick Games / Learn Naturally / Play Together) ve ince ayırıcı çizgiler
- Footer: solda logo + tagline, ortada Home/Games/About, sağda telif metni
- Tüm ölçüler (1116px içerik, 56px header, 304px kart, 262px kart yüksekliği, 121.9px görsel, 39.6px butonlar) ve tipografi (Inter) orijinalle aynı

### Değişen (sadece istenenler)
| Öğe | Eski | Yeni |
|---|---|---|
| Tema | Açık (#FAFCF9) | Koyu (#191919) |
| Ana renk | #2AC752 | **#6EBB30** (gradyan: #8AD63F → #4E8C1F) |
| Vurgu metni | #89C43F | #8AD63F |
| Marka | PLAYINGO | **QUIZ MOUNTAIN** (aynı düzende wordmark + dağ ikonu) |
| Oyun 1 | Grammar Clash (knight görseli) | **Flappy Quiz** (orijinal Flappy Quiz logosu) |
| Oyun 2 | Word Hunt | **Grammar Clash** (orijinal Grammar Clash logosu) |
| Oyun 3 | Quick Quiz | **More Games Soon** ("Yakında", pasif buton) |
| Kart görselleri | Açık illüstrasyonlar | Koyu temaya uyarlanmış logo kompozitleri |

Knight illüstrasyonu orijinalden **şeffaf PNG** olarak çıkarıldı ve koyu zemine yerleştirildi.

## Hero görseli
Şövalye illüstrasyonu yenilendi (`assets/hero-knight.png`, 1256×730, şeffaf PNG).
- Kaynak görselden boş kenarlar kırpıldı, 12 px'lik toz parçacıkları temizlendi
- `fetchpriority="high"` + `decoding="async"` ile en hızlı boyama
- Yalnızca **koyu temada** hafif gölge, açık temada daha yumuşak gölge (`[data-theme="light"] .hero-art img`)

## Arka planda oyun ön yükleme
Ana sayfa tamamen yüklendikten sonra tarayıcı **boşta** kaldığında (`requestIdleCallback`, yedek: 1.5 s) oyunlar sessizce önceden indirilir — kullanıcı hiçbir şey fark etmez, oyuna girince anında açılır:
- Her iki oyunun `index.html`'i `link rel=prefetch` + düşük öncelikli `fetch` ile önbelleğe alınır
- Flappy Quiz'in tüm resimleri (`background-day`, `base`, bulutlar, kuş karelerı, `gameover`, `message`) `Image()` ile ön yüklenir
- Flappy Quiz sesleri (`wing`, `point`, `hit`, `die`, `swoosh` — .wav) prefetch edilir (çalınmaz)
- Grammar Clash'in CDN bağımlılığı (PeerJS) prefetch edilir
- **Oyun kodu sayfa açılışında çalışmaz**, sadece ağ üzerinden indirilir → pil/CPU yükü yok
- Ölçüm: ön yükleme sonrası Flappy Quiz açılışı **~144 ms** (yerel sunucu)

## İkon / arka plan temizliği
Alt bölümdeki "Quick Games", "Learn Naturally", "Play Together" ikonlarının kaynağında şeffaf zemine sızmış beyaz kırıntılar ve gri hale vardı. Yeniden işlendi:
- Arka plan, kenarlardan flood-fill ile ayrıldı; ikona bağlı olmayan parçalar ve tozlar atıldı
- Silüet kenarındaki soluk/gri hale, komşu gerçek renkle değiştirildi (beyaz kontur kalmadı)
- İkon içindeki gerçek beyaz parlamalar korundu; kalp ikonu düzgün yeşil gövde + koyu dış kontur olarak yeniden kuruldu
- 3× çözünürlükte (retina) üretildi, koyu ve açık temada test edildi

## Logo
Sitenin kendi logosu tasarlandı — **QUIZ MOUNTAIN**:

| Dosya | Ne için |
|---|---|
| `assets/logo.png` | Ana wordmark, **açık renk** yazı → koyu zeminlerde (header/footer, koyu tema) |
| `assets/logo-dark.png` | Wordmark, **koyu renk** yazı → açık temada |
| `assets/logo-mark.png` | 512×512 uygulama ikonu (yeşil kare + dağ + bayrak) |
| `assets/favicon-48.png` | Favicon / apple-touch-icon |

İşaret: yuvarlatılmış kare yeşil gradyan (`#8AD63F → #6EBB30 → #4E8C1F`), beyaz çift dağ + sol zirvede bayrak.
Header'da 17 px, footer'da 14–15 px yüksekliğinde kullanılıyor; temaya göre otomatik varyant değişiyor.
Tanıtım sayfası: `logo-preview.html` · görsel: `onizleme/logo-tanitim.png`

## Tema (koyu / açık)
- Sağ üstteki **giriş/avatar alanı ve "Play Now" butonu kaldırıldı**, yerine tek bir **tema butonu** geldi (36×36 daire, güneş/ay ikonu).
- Varsayılan **koyu**; tıklayınca açık temaya geçer, seçim `localStorage` (`qm-theme`) ile hatırlanır.
- Mobilde hamburger menünün içinde "Görünüm → Koyu/Açık" satırı var.
- `meta[name=theme-color]` de temaya göre güncelleniyor (`#191919` / `#FAFCF9`).
- Açık tema: zemin `#FAFCF9`, kartlar `#FFFFFF`, yazı `#1B2019`, footer `#20241F`.

## Oyunlardan çıkış butonu
Her iki oyunun (Flappy Quiz, Grammar Clash) içine eklendi:
- Sağ üstte sabit; masaüstünde **ikon + ÇIKIŞ**, mobilde **sadece ikon**
- 44×44 px dokunma alanı, `env(safe-area-inset-*)` desteği (çentik)
- Basınca oyun döngüsü durur ve ana sayfanın `#games` bölümüne döner · **ESC** de çalışır
- Test edildi: mobil + masaüstü, her iki oyun → ana sayfa ✅

## Mobil
320 / 390 / 820 / 1568 px genişliklerde test edildi: **yatay taşma yok**.
- 820px altında nav → hamburger menü (koyu panel)
- Hero görseli üste geçer, kartlar tek sütuna iner
- Footer tek sütuna hizalanır, safe-area destekli sticky header

## Dosyalar
```
index.html                  → ana sayfa (fontlar gömülü, ~76 KB)
logo-preview.html           → logo tanıtım sayfası
assets/
  logo.png                  → QUIZ MOUNTAIN wordmark (açık renk yazı)
  logo-dark.png             → wordmark (koyu renk yazı, açık tema)
  logo-mark.png             → 512×512 uygulama ikonu
  favicon-48.png            → favicon / apple-touch-icon
  hero-knight.png           → şövalye illüstrasyonu (1256×730, şeffaf)
  game-flappy.png           → Flappy Quiz koyu tema kart görseli
  game-grammar.png          → Grammar Clash koyu tema kart görseli
  game-soon.png             → "Yakında" kart görseli
  ico-sword.png, ico-heart.png, ico-avatar.png,
  ico-gamepad.png, ico-cap.png, ico-people.png
games/Flappy Quiz/          → oyun + çıkış butonu
games/Grammar Clash/        → oyun + çıkış butonu
onizleme/                   → ekran görüntüleri (koyu/açık tema, mobil, logolar, oyun çıkışı)
arsiv/playingo-eski/        → orijinal (açık tema) varlıklar, yedek
quiz-mountain-anasayfa.zip  → yayına hazır paket
```
