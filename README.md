<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/logo.png">
    <img src="assets/logo-dark.png" alt="Quiz Mountain" height="48">
  </picture>
</p>

<p align="center">
  <img src="assets/hero-knight.png" alt="Quiz Mountain şövalye illüstrasyonu" width="420">
</p>

<p align="center"><b>English is better when you play.</b></p>

İngilizce öğrenmeyi oyunla eğlenceli hale getiren küçük bir oyun sitesi. Ana sayfa ve iki oyun içerir; kurulum gerektirmez, tarayıcıda açılır.

## Oyunlar

<table>
  <tr>
    <td align="center" width="33%">
      <img src="assets/game-flappy.png" alt="Flappy Quiz" width="260"><br>
      <b>Flappy Quiz</b><br>
      Kuşu zıplatarak doğru cevabı taşıyan buluta çarptır. Present Simple / Present Continuous soruları, 3 can.<br>
      <code>games/Flappy Quiz/</code>
    </td>
    <td align="center" width="33%">
      <img src="assets/game-grammar.png" alt="Grammar Clash" width="260"><br>
      <b>Grammar Clash</b><br>
      Present Tense Quiz. 2–4 takım yarışır; aynı cihazda ya da farklı cihazlarda (oyun kodu ile, PeerJS) oynanır.<br>
      <code>games/Grammar Clash/</code>
    </td>
    <td align="center" width="33%">
      <img src="assets/game-soon.png" alt="More Games Soon" width="260"><br>
      <b>More Games Soon</b><br>
      Yakında yeni oyunlar eklenecek (pasif kart).
    </td>
  </tr>
</table>

Her iki oyunda da sağ üstte bir **çıkış butonu** vardır (masaüstünde ikon + yazı, mobilde sadece ikon). `ESC` tuşu da ana sayfaya döndürür.

## Ana sayfa

- Header: logo, menü (Home / Games / About) ve tema butonu
- Hero: başlık, açıklama, iki buton ve şövalye görseli
- Oyun kartları: 3'lü ızgara
- Özellik şeridi: Quick Games, Learn Naturally, Play Together
- Footer

**Tema:** Varsayılan koyu tema. Güneş/ay butonuyla açık temaya geçilir ve seçim tarayıcıda hatırlanır (`localStorage`, anahtar: `qm-theme`). Mobilde menüde **Appearance → Dark / Light** satırı bulunur.

**Mobil:** 820 px altında menü hamburger olur, kartlar tek sütuna iner.

**Ön yükleme:** Sayfa yüklendikten sonra tarayıcı boşta kalınca oyun dosyaları arka planda indirilir, böylece oyunlar hızlı açılır. Oyun kodu ana sayfada çalışmaz.

## Çalıştırma

Ek bir kurulum yok. `index.html` dosyasını tarayıcıda açmak yeterli.

Yerel sunucuyla denemek istersen:

```bash
python3 -m http.server 8000
```

Sonra `http://localhost:8000` adresini aç.

> Grammar Clash'te "Play on Different Devices" modu için internet gerekir (PeerJS, CDN üzerinden yüklenir).

## Klasör yapısı

```
index.html                    Ana sayfa
assets/                       Ana sayfa görselleri
games/
  Flappy Quiz/
    index.html
    assets/
      game-objects/           Oyun nesneleri
      sound-effects/          Ses efektleri
      ui/                     Arayüz görselleri
  Grammar Clash/
    index.html
```

## Ana sayfa görselleri (`assets/`)

### Logo ve ikon

| Görsel | Dosya | Boyut | Kullanım |
|---|---|---|---|
| <img src="assets/logo.png" height="24" alt="logo.png"> | [`assets/logo.png`](assets/logo.png) | 410×60 | Wordmark, açık renk yazı. Koyu temada header ve footer. (Açık zeminde görünmeyebilir.) |
| <img src="assets/logo-dark.png" height="24" alt="logo-dark.png"> | [`assets/logo-dark.png`](assets/logo-dark.png) | 410×60 | Wordmark, koyu renk yazı. Açık temada. (Koyu zeminde görünmeyebilir.) |
| <img src="assets/logo-mark.png" width="48" alt="logo-mark.png"> | [`assets/logo-mark.png`](assets/logo-mark.png) | 512×512 | Uygulama ikonu (yeşil kare, dağ ve bayrak). |
| <img src="assets/favicon-48.png" width="32" alt="favicon-48.png"> | [`assets/favicon-48.png`](assets/favicon-48.png) | 48×48 | Favicon. |

### Hero ve oyun kartları

| Görsel | Dosya | Boyut | Kullanım |
|---|---|---|---|
| <img src="assets/hero-knight.png" width="160" alt="hero-knight.png"> | [`assets/hero-knight.png`](assets/hero-knight.png) | 1256×730 | Hero bölümündeki şövalye illüstrasyonu (şeffaf PNG). |
| <img src="assets/game-flappy.png" width="160" alt="game-flappy.png"> | [`assets/game-flappy.png`](assets/game-flappy.png) | 500×254 | Flappy Quiz kart görseli. |
| <img src="assets/game-grammar.png" width="160" alt="game-grammar.png"> | [`assets/game-grammar.png`](assets/game-grammar.png) | 500×254 | Grammar Clash kart görseli. |
| <img src="assets/game-soon.png" width="160" alt="game-soon.png"> | [`assets/game-soon.png`](assets/game-soon.png) | 500×254 | "More Games Soon" kart görseli. |

### İkonlar

| Görsel | Dosya | Boyut | Kullanım |
|---|---|---|---|
| <img src="assets/ico-sword.png" height="40" alt="ico-sword.png"> | [`assets/ico-sword.png`](assets/ico-sword.png) | 129×189 | "Explore Games" butonu. |
| <img src="assets/ico-heart.png" height="40" alt="ico-heart.png"> | [`assets/ico-heart.png`](assets/ico-heart.png) | 114×129 | "How It Works" butonu. |
| <img src="assets/ico-gamepad.png" height="40" alt="ico-gamepad.png"> | [`assets/ico-gamepad.png`](assets/ico-gamepad.png) | 216×183 | Özellik şeridi: Quick Games. |
| <img src="assets/ico-cap.png" height="40" alt="ico-cap.png"> | [`assets/ico-cap.png`](assets/ico-cap.png) | 225×189 | Özellik şeridi: Learn Naturally. |
| <img src="assets/ico-people.png" height="40" alt="ico-people.png"> | [`assets/ico-people.png`](assets/ico-people.png) | 210×219 | Özellik şeridi: Play Together. |
| <img src="assets/ico-avatar.png" height="40" alt="ico-avatar.png"> | [`assets/ico-avatar.png`](assets/ico-avatar.png) | 59×59 | Şu an sayfada kullanılmıyor. |

## Flappy Quiz görselleri ve sesleri

Yol: `games/Flappy Quiz/assets/`

### `game-objects/`

| Görsel | Dosya | Kullanım |
|---|---|---|
| <img src="games/Flappy%20Quiz/assets/game-objects/background-day.png" height="48" alt="background-day.png"> | [`background-day.png`](games/Flappy%20Quiz/assets/game-objects/background-day.png) | Gündüz arka planı |
| <img src="games/Flappy%20Quiz/assets/game-objects/base.png" height="32" alt="base.png"> | [`base.png`](games/Flappy%20Quiz/assets/game-objects/base.png) | Zemin |
| <img src="games/Flappy%20Quiz/assets/game-objects/small-cloud.png" height="32" alt="small-cloud.png"> | [`small-cloud.png`](games/Flappy%20Quiz/assets/game-objects/small-cloud.png) | Küçük bulut (cevap) |
| <img src="games/Flappy%20Quiz/assets/game-objects/normal-cloud.png" height="32" alt="normal-cloud.png"> | [`normal-cloud.png`](games/Flappy%20Quiz/assets/game-objects/normal-cloud.png) | Orta bulut (cevap) |
| <img src="games/Flappy%20Quiz/assets/game-objects/big-cloud.png" height="32" alt="big-cloud.png"> | [`big-cloud.png`](games/Flappy%20Quiz/assets/game-objects/big-cloud.png) | Büyük bulut (cevap) |
| <img src="games/Flappy%20Quiz/assets/game-objects/yellowbird-downflap.png" height="28" alt="yellowbird-downflap.png"> | [`yellowbird-downflap.png`](games/Flappy%20Quiz/assets/game-objects/yellowbird-downflap.png) | Kuş, kanat aşağıda |
| <img src="games/Flappy%20Quiz/assets/game-objects/yellowbird-midflap.png" height="28" alt="yellowbird-midflap.png"> | [`yellowbird-midflap.png`](games/Flappy%20Quiz/assets/game-objects/yellowbird-midflap.png) | Kuş, kanat ortada |
| <img src="games/Flappy%20Quiz/assets/game-objects/yellowbird-upflap.png" height="28" alt="yellowbird-upflap.png"> | [`yellowbird-upflap.png`](games/Flappy%20Quiz/assets/game-objects/yellowbird-upflap.png) | Kuş, kanat yukarıda |

### `ui/`

| Görsel | Dosya | Kullanım |
|---|---|---|
| <img src="games/Flappy%20Quiz/assets/ui/message.png" height="64" alt="message.png"> | [`message.png`](games/Flappy%20Quiz/assets/ui/message.png) | Başlangıç ekranı |
| <img src="games/Flappy%20Quiz/assets/ui/gameover.png" height="32" alt="gameover.png"> | [`gameover.png`](games/Flappy%20Quiz/assets/ui/gameover.png) | Oyun bitti yazısı |
| <img src="games/Flappy%20Quiz/assets/ui/numbers/0.png" height="28" alt="0"> <img src="games/Flappy%20Quiz/assets/ui/numbers/1.png" height="28" alt="1"> <img src="games/Flappy%20Quiz/assets/ui/numbers/2.png" height="28" alt="2"> <img src="games/Flappy%20Quiz/assets/ui/numbers/3.png" height="28" alt="3"> <img src="games/Flappy%20Quiz/assets/ui/numbers/4.png" height="28" alt="4"> <img src="games/Flappy%20Quiz/assets/ui/numbers/5.png" height="28" alt="5"> <img src="games/Flappy%20Quiz/assets/ui/numbers/6.png" height="28" alt="6"> <img src="games/Flappy%20Quiz/assets/ui/numbers/7.png" height="28" alt="7"> <img src="games/Flappy%20Quiz/assets/ui/numbers/8.png" height="28" alt="8"> <img src="games/Flappy%20Quiz/assets/ui/numbers/9.png" height="28" alt="9"> | [`numbers/0.png – 9.png`](games/Flappy%20Quiz/assets/ui/numbers/) | Skor rakamları |

### `sound-effects/`

Her ses hem `.wav` hem `.ogg` olarak var. Oyun `.wav` dosyalarını kullanır.

| Ses | Dosyalar | Ne zaman çalar? |
|---|---|---|
| `wing` | `wing.wav`, `wing.ogg` | Kuş zıplayınca |
| `point` | `point.wav`, `point.ogg` | Doğru cevapta |
| `hit` | `hit.wav`, `hit.ogg` | Yanlış cevapta ve çarpmada |
| `die` | `die.wav`, `die.ogg` | Oyun bitince |
| `swoosh` | `swoosh.wav`, `swoosh.ogg` | Oyun yeniden başlayınca |

## Nasıl oynanır? (Flappy Quiz)

1. Ekrana dokun, tıkla veya `Space` / `↑` tuşuna bas. Kuş zıplar.
2. Soru çıkar ve 5 saniyelik geri sayım başlar. Bu sürede cevabı seç.
3. Süre bitince 3 bulut kuşa doğru gelir. Doğru cevabın olduğu buluta çarp.
4. Doğru cevap 1 puan verir. Yanlış cevap ya da hiçbir buluta çarpmamak 1 can götürür.
5. Zemine ya da tavana çarpmak oyunu bitirir. 3 can bitince de oyun biter.
6. En yüksek skor tarayıcıda saklanır (`localStorage`, anahtar: `flappyQuizEnIyi`).
