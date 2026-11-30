# Heat Dip website

Static site for the Garmin Connect IQ app [Heat Dip - Saunowanie](https://lukaszpszenny.github.io/HeatDip/) — sauna sessions on the watch, sister app to [Cold Dip](https://lukaszpszenny.github.io/ColdDip/).

No build step is required to *serve* the site. Open `index.html` or host the folder as a GitHub Pages project site. To regenerate pages after editing copy, run:

```bash
python3 tools/build_site.py
```

Assets (logo, icons, share graphics, placeholder watch shots) can be regenerated with `python3 tools/make_assets.py`.

## Languages

English (default) plus Polish, German, Czech, Slovak, Finnish, Norwegian (Bokmål), Swedish, Spanish, Russian, Ukrainian, Danish, French, Dutch, Hungarian, Italian and Lithuanian.

Paths: `/`, `/pl/`, `/de/`, `/cs/`, `/sk/`, `/fi/`, `/nb/`, `/sv/`, `/es/`, `/ru/`, `/uk/`, `/da/`, `/fr/`, `/nl/`, `/hu/`, `/it/`, `/lt/`.

On a first visit the English page may redirect to a matching browser language. The choice is stored only in `localStorage` (`heatdip-lang`).

## GitHub Pages

1. Push this folder to a GitHub repository as the repo root (suggested name: `lukaszpszenny/HeatDip`).
2. In the repo: Settings → Pages → Deploy from a branch → `main` / `/ (root)`.
3. Optional: add a `CNAME` file if you use a custom domain. Avoid a clash with saunaapp.pl.

The `.nojekyll` file is already included so GitHub Pages will not run Jekyll.

Relative links work both at the domain root and in a project site (`username.github.io/repo/`). The URLs in `sitemap.xml`, `robots.txt`, canonical tags and `llms.txt` currently assume `https://lukaszpszenny.github.io/HeatDip/`.

## Site flags (`assets/js/config.js`)

All feature toggles live in `window.HEATDIP_CONFIG`. Flip a flag and reload — you do not need to rebuild the HTML.

| Flag | Default | What it does |
|---|---|---|
| `storeUrl` | `""` | **TODO:** paste the Connect IQ listing URL when Heat Dip is published. Empty → “Coming soon” badges instead of store buttons. |
| `unlockUrl` | `""` | **TODO:** paste the KiezelPay unlock URL when the product exists. |
| `goatcounterCode` | `""` | **TODO:** create [heatdip.goatcounter.com](https://heatdip.goatcounter.com) and set this to `"heatdip"`. Empty = no counter. |
| `notifyUrl` / `notifyKey` | `""` | Optional Supabase (or similar) endpoint for the notify/club forms. Empty = forms fall back to e-mail. Do not reuse the Cold Dip table. |
| `showVideo` / `youtubeId` | off | Video section. |
| `showSupport` / `supportUrl` | off | “Buy me a coffee” block. |
| `showTestimonials` | `false` | Quotes. Keep off until there are reviews you may show. |
| `instinctPending` | `false` | “Coming soon” badge on models that are in the build but not yet in the store. |
| `showPro` | `false` | Leave false. Heat Dip has no free/Pro split. |
| `coldDipSiteUrl` / `coldDipStoreUrl` | live Cold Dip links | Used by the sister-app section. |

The device list used by the watch checker is the same 133-watch list as Cold Dip (`assets/js/devices.js`).

Screenshot gallery: the current images are **placeholders** (on-brand mock screens). Replace `assets/img/promo/` and `assets/img/placeholders/` with real Connect IQ screenshots when they exist. Official captures in `/workspace/heatdip-screens/` were blank at the time this site was built, so they were not used.

## Flags

Language-switcher flags in `assets/flags/` come from the 4×3 SVG files of the [flag-icons](https://github.com/lipis/flag-icons) project (MIT license).

## Pricing copy

The site describes a **14-day free trial**, then a **one-time $2.99** payment through KiezelPay (card or PayPal). All features are included. Do not mention BLIK.

## Cold Dip

This site links to Cold Dip in the sister-app section, the contrast guide, the footer and `llms.txt`. Do not change the live Cold Dip site from this repository.

## Licence / credit

Site layout and components follow the Cold Dip website. The Heat Dip logo is an original sister mark (sun over a steam wave, warm palette).
