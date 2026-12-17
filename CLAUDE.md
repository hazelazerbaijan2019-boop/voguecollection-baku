# Vogue Collection Baku — gəlinlik saytı

Instagram: @voguecollection_baku ("Luxury Atelier & Boutique", sahibi Lalə Akifqızı @lale_akifqizi).
Sayt `~/cemalyilmaz-baku` güzgüsündən (build edilmiş Vite bundle, mənbə kodu yoxdur) rebrend edilib, 2026-12-15.

## Quruluş
- `site/` — yayımlanan statik fayllar (AZ/EN/RU, 3D monoqram, 20 model, gəlinlərimiz, prova randevusu).
- `tools/rebrand.py` — Cemal mətnləri, əlaqə, ünvan, loqo path-ları → Vogue. Təkrar işlətmək zərərsizdir; qalıq "Cemal/Türkiyə" tapsa exit 1.
- `tools/media.py` — şəkil/video xəritəsi (IMG/VID). `python3 -I tools/media.py d01-1 e83` yalnız verilən şəkilləri yenidən kəsir.
  Mənbə: `insta voguecollection_baku 60` → `Downloads\Yuklemeler\voguecollection_baku`.
  Hər şəkil kəsildikdən sonra `tools/upscale.py` ilə 4x böyüdülür (Real-ESRGAN realesr-general-x4v3, dn=0.3, CPU, ~50 san/şəkil).
  Tələb: `~/.venvs/esrgan` (torch cpu, pillow, numpy) + `~/.cache/esrgan/realesr-general-{x4v3,wdn-x4v3}.pth`.
  `stock:` mənbələri `tools/stock/`-dadır (Pexels, pulsuz, müəllif adı tələb olunmur): kasting sualının Restoran / Açıq hava / Kiçik ailə toyu şəkilləri (`q-*`). Saray zalı = Instagram kadrı.
- `site/uc-gece/` + `assets/uc-gece.{js,css}` — «Üç gecə» (nişan/xına/toy) səhifəsi, əl ilə yazılıb (bundle-dan kənar), mətnlər js-də az/en/ru. Şəkillər `g-*` (media.py). Paket şərtləri müştəri ilə təsdiqlənməyib.
- `assets/toy-plani-*.js` əl ilə yenidən yazılıb: toy + istəyə görə nişan (`?n=`) və xına (`?x=`) tarixləri bir qrafikdə.
- `tools/logo-gen.mjs` — "VC" monoqramı və yazı (Playfair, opentype.js; scratchpad-da quraşdırılıb) → `tools/logo.json`.
- `tools/cards.mjs` + `cards.html` — og/*.jpg (29 kart), logo-full, ikonlar. Headless Chrome, bir-bir.
- `tools/clicktest.ps1` — real CDP klikləri (filtr, ♡, Seçimlərim, WhatsApp, EN, əlaqə, JS xətası).

## Baxış / test / yayım
- `cd site && python3 -m http.server 5930` → http://localhost:5930
- `powershell.exe -ExecutionPolicy Bypass -File "$(wslpath -w tools/clicktest.ps1)"`
- Yayım: `npx wrangler deploy` → voguecollection-baku.mehsul-agent.workers.dev (hələ yayımlanmayıb)
- Canlı (2026-12-17): `npx wrangler pages deploy site --project-name voguecollection-baku --branch main --commit-dirty=true` → https://voguecollection-baku.pages.dev

## Faktlar (Instagram, 2026-12-15)
Azadlıq pr. 101E (28 May, Bazar Store-un qarşısı) · WhatsApp +994 55 277 56 35 · 27.5K izləyici ·
2026 oktyabr Baku Crystal Hall sərgisi (Comelson Expo) · toy/ziyafət geyimi, satış.

## Açıq suallar
- İş saatları şablondan qalıb (B.e.–Şənbə 10–20, Bazar 11–19) — Vogue-un real saatları bilinmir.
- Telefon: yalnız WhatsApp nömrəsi var; sabit nömrə yoxdur.
- 20 modelin adları (Lalə, Nərgiz…) şablondandır; Vogue-un öz model adları yoxdur.
- Satış/icarə, qiymət, 3 sahibdən kim əlaqə şəxsidir — bilinmir.
- Şəkillər reels kadrlarıdır (telefon keyfiyyəti); peşəkar çəkiliş saytı xeyli gücləndirər.
