#!/usr/bin/env python3
"""Generate Heat Dip logo, icons, share graphics and placeholder shots."""
from __future__ import annotations

import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path("/workspace/heatdip-site")
IMG = ROOT / "assets" / "img"
FONT = "/usr/share/fonts/truetype/sand-box/google/Noto Sans/NotoSans-VariableFont_wdth,wght.ttf"

AMBER = (240, 161, 92)
AMBER_LT = (255, 214, 160)
AMBER_DK = (196, 106, 40)
EMBER = (80, 28, 14)
EMBER_DK = (32, 10, 6)
CREAM = (248, 238, 228)
WAVE = (255, 248, 240)


def font(size, weight=600):
    f = ImageFont.truetype(FONT, size=size)
    try:
        f.set_variation_by_axes({"wght": weight})
    except Exception:
        pass
    return f


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(len(a)))


def draw_logo(size=1024):
    """Sister mark to Cold Dip: sunburst over a steam wave, warm palette."""
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    px = img.load()
    cx = cy = size / 2
    r = size / 2 - 1
    # Circular fill: warm sky on top, deep ember below
    for y in range(size):
        for x in range(size):
            dx, dy = x - cx + 0.5, y - cy + 0.5
            if dx * dx + dy * dy > r * r:
                continue
            t = (y / size)
            if t < 0.48:
                c = lerp((255, 176, 96), (232, 120, 48), t / 0.48)
            elif t < 0.55:
                u = (t - 0.48) / 0.07
                c = lerp((232, 120, 48), (92, 32, 16), u)
            else:
                u = (t - 0.55) / 0.45
                c = lerp((72, 24, 12), (28, 8, 5), u)
            px[x, y] = (*c, 255)

    draw = ImageDraw.Draw(img)
    # Soft highlight
    overlay = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)
    od.ellipse((size * 0.12, size * 0.05, size * 0.88, size * 0.55), fill=(255, 230, 190, 50))
    img = Image.alpha_composite(img, overlay)
    draw = ImageDraw.Draw(img)

    # Sunburst in the upper half (counterpart to Cold Dip's snowflake)
    scx, scy = size * 0.5, size * 0.36
    rays = 8
    for i in range(rays):
        ang = -math.pi / 2 + i * (2 * math.pi / rays)
        inner = size * 0.055
        outer = size * 0.20 if i % 2 == 0 else size * 0.155
        width = 0.13 if i % 2 == 0 else 0.09
        p1 = (scx + math.cos(ang - width) * inner, scy + math.sin(ang - width) * inner)
        p2 = (scx + math.cos(ang) * outer, scy + math.sin(ang) * outer)
        p3 = (scx + math.cos(ang + width) * inner, scy + math.sin(ang + width) * inner)
        draw.polygon([p1, p2, p3], fill=WAVE)
    # Sun core
    cr = size * 0.07
    draw.ellipse((scx - cr, scy - cr, scx + cr, scy + cr), fill=WAVE)
    # Slight inner amber to give depth
    cr2 = size * 0.032
    draw.ellipse((scx - cr2, scy - cr2, scx + cr2, scy + cr2), fill=(255, 196, 110, 255))

    # Steam / löyly wave across the middle (counterpart to Cold Dip's water line)
    def wave_y(x, amp, phase, mid):
        return mid + amp * math.sin(x / size * math.pi * 2 + phase) + amp * 0.35 * math.sin(x / size * math.pi * 4 + phase * 1.7)

    mid = size * 0.58
    pts_top = [(0, size)] + [(x, wave_y(x, size * 0.035, 0.2, mid)) for x in range(0, size + 1, 4)] + [(size, size)]
    # We don't fill below with a new color (already painted). Draw the cream wave stroke as a thick ribbon.
    ribbon = []
    for x in range(0, size + 1, 3):
        ribbon.append((x, wave_y(x, size * 0.038, 0.15, mid) - size * 0.018))
    for x in range(size, -1, -3):
        ribbon.append((x, wave_y(x, size * 0.038, 0.15, mid) + size * 0.018))
    draw.polygon(ribbon, fill=WAVE)
    # Second thinner steam wisp above
    wisp = []
    mid2 = size * 0.52
    for x in range(int(size * 0.12), int(size * 0.88), 3):
        wisp.append((x, wave_y(x, size * 0.02, 2.4, mid2) - size * 0.008))
    for x in range(int(size * 0.88), int(size * 0.12), -3):
        wisp.append((x, wave_y(x, size * 0.02, 2.4, mid2) + size * 0.008))
    # only a faint wisp, clipped to circle already because we paint on the circle
    draw.polygon(wisp, fill=(255, 248, 240, 180))

    # Re-mask to a clean circle (wave may have spilled)
    mask = Image.new("L", (size, size), 0)
    ImageDraw.Draw(mask).ellipse((1, 1, size - 2, size - 2), fill=255)
    out = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    out.paste(img, (0, 0), mask)
    return out


def save_icon_set(logo: Image.Image):
    IMG.mkdir(parents=True, exist_ok=True)
    logo.save(IMG / "logo.png", optimize=True)
    # webp
    logo.save(IMG / "logo.webp", "WEBP", quality=90, method=6)
    logo.resize((64, 64), Image.Resampling.LANCZOS).save(IMG / "logo-64.png", optimize=True)

    def pad_square(src, s, bg=(20, 10, 7, 255)):
        canvas = Image.new("RGBA", (s, s), bg)
        m = int(s * 0.08)
        resized = src.resize((s - 2 * m, s - 2 * m), Image.Resampling.LANCZOS)
        canvas.paste(resized, (m, m), resized)
        return canvas.convert("RGB") if bg[3] == 255 else canvas

    # App icons: logo almost full-bleed on dark amber bg
    for s, name in ((192, "icon-192.png"), (512, "icon-512.png")):
        canvas = Image.new("RGBA", (s, s), (20, 10, 7, 255))
        m = int(s * 0.06)
        r = logo.resize((s - 2 * m, s - 2 * m), Image.Resampling.LANCZOS)
        canvas.paste(r, (m, m), r)
        canvas.convert("RGB").save(IMG / name, optimize=True)

    # apple touch 180
    s = 180
    canvas = Image.new("RGBA", (s, s), (20, 10, 7, 255))
    m = 8
    r = logo.resize((s - 2 * m, s - 2 * m), Image.Resampling.LANCZOS)
    canvas.paste(r, (m, m), r)
    canvas.convert("RGB").save(IMG / "apple-touch-icon.png", optimize=True)

    # favicon 32 and ico
    fav = logo.resize((32, 32), Image.Resampling.LANCZOS)
    bg = Image.new("RGBA", (32, 32), (20, 10, 7, 255))
    bg.paste(fav, (0, 0), fav)
    bg.convert("RGB").save(IMG / "favicon-32.png", optimize=True)
    # multi-size ico
    ico_imgs = []
    for s in (16, 32, 48):
        im = logo.resize((s, s), Image.Resampling.LANCZOS)
        c = Image.new("RGBA", (s, s), (20, 10, 7, 255))
        c.paste(im, (0, 0), im)
        ico_imgs.append(c)
    ico_imgs[0].save(IMG / "favicon.ico", format="ICO", sizes=[(16, 16), (32, 32), (48, 48)], append_images=ico_imgs[1:])

    # compact icon.webp
    logo.resize((256, 256), Image.Resampling.LANCZOS).save(IMG / "icon.webp", "WEBP", quality=90, method=6)
    logo.resize((256, 256), Image.Resampling.LANCZOS).save(IMG / "icon.png", optimize=True)


def make_hero_bg():
    """Soft dark sauna glow, used as a faint atmosphere layer."""
    w, h = 1600, 1000
    img = Image.new("RGB", (w, h), (20, 10, 7))
    px = img.load()
    for y in range(h):
        for x in range(w):
            # radial warm glow top-right + left ember
            dx1 = (x - w * 0.78) / w
            dy1 = (y - h * 0.05) / h
            g1 = math.exp(-(dx1 * dx1 * 6 + dy1 * dy1 * 10)) * 0.45
            dx2 = (x - w * 0.08) / w
            dy2 = (y - h * 0.25) / h
            g2 = math.exp(-(dx2 * dx2 * 8 + dy2 * dy2 * 8)) * 0.28
            # subtle horizontal wood grain
            grain = 0.04 * math.sin(y * 0.09 + math.sin(x * 0.02) * 3)
            r = int(20 + 180 * g1 + 90 * g2 + 12 * grain)
            g = int(10 + 90 * g1 + 35 * g2 + 6 * grain)
            b = int(7 + 30 * g1 + 12 * g2)
            px[x, y] = (min(255, r), min(255, g), min(255, b))
    img = img.filter(ImageFilter.GaussianBlur(radius=8))
    img.save(IMG / "hero-bg.webp", "WEBP", quality=82, method=6)
    return img


def rounded_rect(draw, box, radius, fill, outline=None, width=1):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def draw_watch(canvas, cx, cy, diameter, face_text, accent=(240, 161, 92)):
    """Draw a simple round Garmin-like watch."""
    d = ImageDraw.Draw(canvas)
    bezel = diameter
    x0, y0 = cx - bezel // 2, cy - bezel // 2
    # strap
    sw = int(bezel * 0.42)
    sh = int(bezel * 0.55)
    d.rounded_rectangle((cx - sw // 2, y0 - sh + 8, cx + sw // 2, y0 + 20), radius=18, fill=(28, 22, 20))
    d.rounded_rectangle((cx - sw // 2, y0 + bezel - 20, cx + sw // 2, y0 + bezel + sh - 8), radius=18, fill=(28, 22, 20))
    # bezel
    d.ellipse((x0 - 8, y0 - 8, x0 + bezel + 8, y0 + bezel + 8), fill=(50, 42, 38), outline=(90, 78, 70), width=3)
    d.ellipse((x0, y0, x0 + bezel, y0 + bezel), fill=(12, 8, 6), outline=(70, 60, 54), width=4)
    # face
    pad = 14
    d.ellipse((x0 + pad, y0 + pad, x0 + bezel - pad, y0 + bezel - pad), fill=(10, 6, 5))
    # text
    lines = face_text
    total_h = 0
    fonts = []
    for kind, text in lines:
        if kind == "kicker":
            f = font(max(14, bezel // 16), 600)
        elif kind == "big":
            f = font(max(28, bezel // 6), 800)
        elif kind == "mid":
            f = font(max(16, bezel // 12), 650)
        else:
            f = font(max(13, bezel // 18), 500)
        fonts.append((f, text, kind))
        bbox = f.getbbox(text)
        total_h += (bbox[3] - bbox[1]) + 8
    ty = cy - total_h // 2
    for f, text, kind in fonts:
        bbox = f.getbbox(text)
        tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
        color = accent if kind in ("kicker", "big") else CREAM
        if kind == "muted":
            color = (180, 150, 130)
        d.text((cx - tw / 2 - bbox[0], ty - bbox[1]), text, font=f, fill=color)
        ty += th + 8


def make_placeholder_shots():
    """On-brand watch mockups used until real Connect IQ screenshots exist."""
    out_dir = IMG / "placeholders"
    out_dir.mkdir(parents=True, exist_ok=True)
    shots = [
        ("start", "SAUNA", "Ready", "HR  --", "START"),
        ("sauna", "SAUNA  ·  R1", "08:42", "HR  118", "LAP → cool"),
        ("cool", "COOLING", "02:15", "HR  102", "LAP → rest"),
        ("summary", "SUMMARY", "3 rounds", "24:10 in heat", "SAVE"),
    ]
    paths = []
    for name, a, b, c, d in shots:
        w, h = 720, 900
        img = Image.new("RGB", (w, h), (16, 8, 5))
        # glow
        overlay = Image.new("RGB", (w, h), (16, 8, 5))
        px = overlay.load()
        for y in range(h):
            for x in range(w):
                g = math.exp(-(((x - w / 2) / w) ** 2 * 8 + ((y - h * 0.42) / h) ** 2 * 6))
                px[x, y] = (int(16 + 70 * g), int(8 + 30 * g), int(5 + 8 * g))
        img = overlay
        draw_watch(
            img,
            w // 2,
            int(h * 0.48),
            520,
            [("kicker", a), ("big", b), ("mid", c), ("muted", d)],
        )
        # caption bar
        dr = ImageDraw.Draw(img)
        f = font(18, 500)
        label = "Preview · screenshots coming soon"
        bbox = f.getbbox(label)
        dr.text(((w - (bbox[2] - bbox[0])) / 2, h - 48), label, font=f, fill=(160, 130, 110))
        path = out_dir / f"{name}.webp"
        img.save(path, "WEBP", quality=88, method=6)
        img.save(out_dir / f"{name}.png", optimize=True)
        paths.append(path)
    # also copy into promo/en as default promo art
    promo = IMG / "promo"
    promo.mkdir(exist_ok=True)
    mapping = [("start", "1"), ("sauna", "2"), ("summary", "3")]
    for src, dst in mapping:
        im = Image.open(out_dir / f"{src}.png")
        # Used as a shared default; language pages can point here.
        im.save(promo / f"{dst}.webp", "WEBP", quality=88, method=6)
        im.save(promo / f"{dst}.png", optimize=True)
    return paths


# Taglines for OG / share cards (short)
TAGLINES = {
    "en": "Sauna sessions on your Garmin",
    "pl": "Seanse sauny na zegarku Garmin",
    "de": "Saunagänge auf deiner Garmin",
    "cs": "Saunování na vašich Garmin hodinkách",
    "sk": "Saunovanie na vašich hodinách Garmin",
    "hu": "Szaunázás a Garmin órádon",
    "es": "Sesiones de sauna en tu Garmin",
    "fi": "Saunavuorot Garmin-kellossasi",
    "sv": "Bastusessioner på din Garmin",
    "nb": "Saunaøkter på din Garmin",
    "ru": "Сеансы сауны на ваших Garmin",
    "uk": "Сеанси сауни на вашому Garmin",
    "lt": "Pirties seansai jūsų Garmin",
    "da": "Saunasesioner på dit Garmin-ur",
    "fr": "Séances de sauna sur votre Garmin",
    "nl": "Saunasessies op je Garmin",
    "it": "Sessioni di sauna sul tuo Garmin",
}

SUBS = {
    "en": "14-day free trial, then $2.99 once. All features included.",
    "pl": "14 dni za darmo, potem jednorazowo 2,99 $. Wszystkie funkcje w cenie.",
    "de": "14 Tage kostenlos, danach einmalig 2,99 $. Alle Funktionen inklusive.",
    "cs": "14 dní zdarma, poté jednorázově 2,99 $. Všechny funkce v ceně.",
    "sk": "14 dní zadarmo, potom jednorazovo 2,99 $. Všetky funkcie v cene.",
    "hu": "14 nap ingyen, utána egyszeri 2,99 $. Minden funkció benne van.",
    "es": "14 días gratis, luego 2,99 $ una sola vez. Todas las funciones incluidas.",
    "fi": "14 päivää ilmaiseksi, sitten kertamaksu 2,99 $. Kaikki ominaisuudet mukana.",
    "sv": "14 dagar gratis, sedan 2,99 $ en gång. Alla funktioner ingår.",
    "nb": "14 dager gratis, deretter 2,99 $ én gang. Alle funksjoner inkludert.",
    "ru": "14 дней бесплатно, затем разово 2,99 $. Все функции включены.",
    "uk": "14 днів безкоштовно, потім разово 2,99 $. Усі функції включено.",
    "lt": "14 dienų nemokamai, paskui vieną kartą 2,99 $. Visos funkcijos įskaičiuotos.",
    "da": "14 dage gratis, derefter 2,99 $ én gang. Alle funktioner er inkluderet.",
    "fr": "14 jours gratuits, puis 2,99 $ une seule fois. Toutes les fonctions incluses.",
    "nl": "14 dagen gratis, daarna eenmalig $ 2,99. Alle functies inbegrepen.",
    "it": "14 giorni gratis, poi 2,99 $ una tantum. Tutte le funzioni incluse.",
}


def fit_text(text, max_size, min_size, weight, max_width):
    for s in range(max_size, min_size - 1, -2):
        f = font(s, weight)
        if f.getbbox(text)[2] - f.getbbox(text)[0] <= max_width:
            return f
    return font(min_size, weight)


def wrap_text(text, f, max_width):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if f.getbbox(trial)[2] - f.getbbox(trial)[0] <= max_width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines or [text]


def make_og(logo, lang, tagline, sub):
    w, h = 1200, 630
    img = Image.new("RGB", (w, h), (20, 10, 7))
    px = img.load()
    for y in range(h):
        for x in range(w):
            g1 = math.exp(-(((x - 980) / 1200) ** 2 * 5 + ((y - 80) / 630) ** 2 * 7))
            g2 = math.exp(-(((x - 80) / 1200) ** 2 * 8 + ((y - 500) / 630) ** 2 * 6))
            r = int(20 + 150 * g1 + 60 * g2)
            g = int(10 + 75 * g1 + 22 * g2)
            b = int(7 + 22 * g1 + 8 * g2)
            px[x, y] = (min(255, r), min(255, g), min(255, b))
    img = img.filter(ImageFilter.GaussianBlur(2))
    d = ImageDraw.Draw(img)
    mark = logo.resize((200, 200), Image.Resampling.LANCZOS)
    img.paste(mark, (80, 80), mark)
    d.text((300, 110), "Heat Dip", font=font(72, 800), fill=CREAM)
    tf = fit_text(tagline, 42, 26, 600, 1000)
    y = 210
    for line in wrap_text(tagline, tf, 1000):
        d.text((80, y) if y > 250 else (300 if y == 210 and tf.size >= 36 else 80, y if y > 210 else 210), line, font=tf, fill=AMBER)
        # simpler: always from x=80 under the title row
        y += (tf.getbbox(line)[3] - tf.getbbox(line)[1]) + 8
    # redo tagline cleanly under title
    img2 = Image.new("RGB", (w, h), (20, 10, 7))
    px = img2.load()
    for y_ in range(h):
        for x in range(w):
            g1 = math.exp(-(((x - 980) / 1200) ** 2 * 5 + ((y_ - 80) / 630) ** 2 * 7))
            g2 = math.exp(-(((x - 80) / 1200) ** 2 * 8 + ((y_ - 500) / 630) ** 2 * 6))
            r = int(20 + 150 * g1 + 60 * g2)
            g = int(10 + 75 * g1 + 22 * g2)
            b = int(7 + 22 * g1 + 8 * g2)
            px[x, y_] = (min(255, r), min(255, g), min(255, b))
    img2 = img2.filter(ImageFilter.GaussianBlur(2))
    img = img2
    d = ImageDraw.Draw(img)
    img.paste(mark, (72, 150), mark)
    d.text((300, 168), "Heat Dip", font=font(76, 800), fill=CREAM)
    y = 270
    tf = fit_text(tagline, 40, 26, 650, 820)
    for line in wrap_text(tagline, tf, 820):
        d.text((300, y), line, font=tf, fill=AMBER)
        y += (tf.getbbox(line)[3] - tf.getbbox(line)[1]) + 6
    sf = font(24, 500)
    y = max(y + 16, 420)
    for line in wrap_text(sub, sf, 1040):
        d.text((72, y), line, font=sf, fill=(196, 168, 148))
        y += 34
    share = IMG / "share"
    share.mkdir(exist_ok=True)
    img.save(share / f"og-{lang}.jpg", "JPEG", quality=90, optimize=True)
    if lang == "en":
        img.save(IMG / "og.jpg", "JPEG", quality=90, optimize=True)
        img.save(IMG / "og.webp", "WEBP", quality=88, method=6)
    return img


def make_post(logo, lang, tagline, sub):
    w, h = 720, 900
    img = Image.new("RGB", (w, h), (20, 10, 7))
    px = img.load()
    for y in range(h):
        for x in range(w):
            g1 = math.exp(-(((x - 520) / 720) ** 2 * 5 + ((y - 120) / 900) ** 2 * 6))
            r = int(20 + 160 * g1)
            g = int(10 + 80 * g1)
            b = int(7 + 24 * g1)
            px[x, y] = (min(255, r), min(255, g), min(255, b))
    img = img.filter(ImageFilter.GaussianBlur(2))
    d = ImageDraw.Draw(img)
    mark = logo.resize((220, 220), Image.Resampling.LANCZOS)
    img.paste(mark, ((w - 220) // 2, 80), mark)
    # title
    f = font(64, 800)
    bbox = f.getbbox("Heat Dip")
    d.text(((w - (bbox[2] - bbox[0])) / 2, 330), "Heat Dip", font=f, fill=CREAM)
    tf = fit_text(tagline, 32, 22, 600, 600)
    y = 430
    for line in wrap_text(tagline, tf, 600):
        bb = tf.getbbox(line)
        d.text(((w - (bb[2] - bb[0])) / 2, y), line, font=tf, fill=AMBER)
        y += (bb[3] - bb[1]) + 6
    sf = font(22, 500)
    y += 16
    for line in wrap_text(sub, sf, 600):
        bb = sf.getbbox(line)
        d.text(((w - (bb[2] - bb[0])) / 2, y), line, font=sf, fill=(196, 168, 148))
        y += 32
    share = IMG / "share"
    img.save(share / f"heatdip-post-{lang}.jpg", "JPEG", quality=90, optimize=True)


def main():
    print("logo…")
    logo = draw_logo(1024)
    save_icon_set(logo)
    print("hero-bg…")
    make_hero_bg()
    print("placeholders…")
    make_placeholder_shots()
    print("og + posts…")
    for lang, tag in TAGLINES.items():
        make_og(logo, lang, tag, SUBS[lang])
        make_post(logo, lang, tag, SUBS[lang])
    # generic fallback names
    (IMG / "share" / "og-en.jpg").replace  # noqa
    print("done")


if __name__ == "__main__":
    main()
