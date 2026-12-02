# HTML rendering for the Heat Dip static site.
from __future__ import annotations

import html
import json
from pathlib import Path

from meta import (
    ALT_NAMES, ASSET_V, AUTHOR, CITY, COLDDIP_SITE, COLDDIP_STORE, COUNTRY,
    CSS_V, EMAIL, FLAG_V, GUIDE_DIR, GUIDE_FILES, JS_APP_V, JS_CONFIG_V,
    JS_DEVICES_V, JS_EXTRAS_V, JS_LANG_V, LANGS, LANG_FLAG, LANG_IDS,
    LANG_LOCALE, LANG_NAME, PRIVACY_FILE, REPO_PATH, SEO_SLUG, SITE_HOST,
    UPDATED, UPDATED_HUMAN, YEAR, UNLOCK_LABEL, UNLOCK_URL, guide_rel, href_between, lang_prefix,
    page_url, privacy_rel, seo_rel,
)

E = html.escape

FACE_STORE = "https://apps.garmin.com/apps/d3247a43-3e45-467b-ab33-db968f41af99"
FACE_LISTINGS = json.loads((Path(__file__).parent / "i18n" / "face_listings.json").read_text(encoding="utf-8"))


def colddip_home(lang):
    """Cold Dip home in the same language (English lives at the site root)."""
    return COLDDIP_SITE if lang == "en" else COLDDIP_SITE + lang + "/"

def with_unlock(text):
    """Escape text, then turn kzl.io/heat-dip into a KiezelPay link."""
    s = E(text)
    link = (
        f'<a href="{UNLOCK_URL}" data-unlock rel="noopener" target="_blank">{E(UNLOCK_LABEL)}</a>'
    )
    return s.replace(E(UNLOCK_LABEL), link).replace("{unlock}", link)



def flag_src(root, lang):
    return f"{root}assets/flags/{LANG_FLAG[lang]}.png?v={FLAG_V}"


def lang_panel(root, here, here_rel, current_file_for_lang):
    """current_file_for_lang(lang) -> relative path from that language home (may be '')."""
    items = []
    for lang, name, _flag, _loc in LANGS:
        href = href_between(here, here_rel, lang, current_file_for_lang(lang))
        cur = ' aria-current="page"' if lang == here else ""
        items.append(
            f'<li><a href="{E(href)}" hreflang="{lang}" lang="{lang}"{cur}>'
            f'<img class="lang-flag" src="{flag_src(root, lang)}" alt="" width="18" height="13">{E(name)}</a></li>'
        )
    return '<ul class="lang-panel">' + "".join(items) + "</ul>"


def hreflang_links(here, here_rel, current_file_for_lang):
    tags = []
    for lang, *_ in LANGS:
        url = page_url(lang, current_file_for_lang(lang))
        tags.append(f'<link rel="alternate" hreflang="{lang}" href="{E(url)}">')
    tags.append(f'<link rel="alternate" hreflang="x-default" href="{E(page_url("en", current_file_for_lang("en")))}">')
    return "\n  ".join(tags)


def og_locales():
    lines = [f'<meta property="og:locale" content="{LANG_LOCALE["en"]}">']  # overwritten per page
    return lines


def head_common(t, lang, root, title, description, canonical, og_image, og_alt, page_rel, file_for_lang, og_type="website", extra="", robots=None):
    loc = LANG_LOCALE[lang]
    alts = "\n  ".join(
        f'<meta property="og:locale:alternate" content="{LANG_LOCALE[l]}">'
        for l, *_ in LANGS if l != lang
    )
    robots_tag = f'<meta name="robots" content="{E(robots)}">\n  ' if robots else ""
    # rewrite hreflang/canonical at runtime like Cold Dip, plus static values
    rewrite = f"""<script>
  (function () {{
    var LANGS = {json.dumps(LANG_IDS)};
    var parts = location.pathname.split("/").filter(Boolean);
    if (parts.length && parts[parts.length - 1] === "index.html") parts.pop();
    // drop language folder
    if (parts.length && LANGS.indexOf(parts[parts.length - 1]) !== -1) parts.pop();
    // drop trailing known leaf folders for this page? keep host+repo root only
    var rootUrl = location.origin + "/" + (parts.length ? parts.join("/") + "/" : "");
    // For GitHub project pages the last remaining part is the repo name; that's correct.
    function abs(lang, rel) {{
      var base = (!lang || lang === "en" || lang === "x-default") ? rootUrl : rootUrl + lang + "/";
      return base + (rel || "");
    }}
    // Static hreflang already has full URLs; leave them when opened as a file.
    if (location.protocol === "file:") return;
  }})();
  </script>"""
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  {first_visit_script() if lang == "en" and page_rel == "" else ""}
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <title>{E(title)}</title>
  <meta name="description" content="{E(description)}">
  {robots_tag}<meta name="author" content="{E(AUTHOR)}">
  <meta name="theme-color" content="#140a07">
  <meta name="color-scheme" content="dark">
  <meta property="og:type" content="{og_type}">
  <meta property="og:site_name" content="Heat Dip - Saunowanie">
  <meta property="og:title" content="{E(title)}">
  <meta property="og:description" content="{E(description)}">
  <meta property="og:url" content="{E(canonical)}">
  <meta property="og:image" content="{E(og_image)}">
  <meta property="og:image:type" content="image/jpeg">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="{E(og_alt)}">
  <meta property="og:locale" content="{loc}">
  {alts}
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{E(title)}">
  <meta name="twitter:description" content="{E(description)}">
  <meta name="twitter:image" content="{E(og_image)}">
  <meta name="twitter:image:alt" content="{E(og_alt)}">
  <link rel="canonical" href="{E(canonical)}">
  <link rel="sitemap" type="application/xml" title="Sitemap" href="{SITE_HOST}/sitemap.xml">
  <link rel="icon" href="{root}assets/img/favicon.ico" sizes="any">
  <link rel="icon" type="image/png" href="{root}assets/img/favicon-32.png" sizes="32x32">
  <link rel="apple-touch-icon" href="{root}assets/img/apple-touch-icon.png">
  <link rel="manifest" href="{root}site.webmanifest">
  <meta name="apple-mobile-web-app-title" content="Heat Dip - Saunowanie">
  {hreflang_links(lang, page_rel, file_for_lang)}
  <link rel="stylesheet" href="{root}assets/css/style.css?v={CSS_V}">
  {rewrite}
  {extra}
</head>"""


def first_visit_script():
    langs = [l for l in LANG_IDS if l != "en"]
    return f"""<script>
  /* First visit on the English root: jump to the browser language before anything renders (same rules as assets/js/lang.js). */
  (function () {{
    try {{
      if (location.protocol === "file:" || localStorage.getItem("heatdip-lang")) return;
      var L = {json.dumps(langs)};
      var A = {{ no: "nb", nn: "nb" }};
      var list = navigator.languages && navigator.languages.length ? navigator.languages : [navigator.language || "en"];
      for (var i = 0; i < list.length; i++) {{
        var c = String(list[i] || "").toLowerCase().replace("_", "-"), s = c.split("-")[0];
        if (c === "pt-br" || s === "en") return;
        var w = L.indexOf(s) !== -1 ? s : A[s];
        if (w) {{ localStorage.setItem("heatdip-lang", w); location.replace(w + "/" + location.search + location.hash); return; }}
      }}
    }} catch (e) {{}}
  }})();
  </script>
  """


def header(t, lang, root, here_rel, file_for_lang, cta_href, cta_label, cta_soon=True):
    home = href_between(lang, here_rel, lang, "")
    # hash links on inner pages should go to the language home + hash
    def h(anchor):
        if here_rel == "":
            return anchor
        return href_between(lang, here_rel, lang, "") + anchor

    store_btn = ""
    if cta_soon:
        store_btn = f'<a class="header-cta" data-store-soon href="{E(h("#notify"))}">{E(t["nav_cta_soon"])}</a><a class="header-cta" data-store hidden href="#" rel="noopener" target="_blank">{E(t["nav_cta"])}</a>'
    else:
        store_btn = f'<a class="header-cta" href="{E(cta_href)}" rel="noopener" target="_blank">{E(cta_label)}</a>'

    return f"""  <header class="header">
    <div class="wrap">
      <a class="brand" href="{E(home)}" aria-label="Heat Dip">
        <img src="{root}assets/img/logo.webp" width="36" height="36" alt="" decoding="async">
        Heat Dip
      </a>
      <nav class="nav">
        <a href="{E(h("#features"))}">{E(t["nav_features"])}</a>
        <a class="nav-pro" href="{E(h("#price"))}">{E(t["nav_price"])}</a>
        <a href="{E(h("#watches"))}">{E(t["nav_watches"])}</a>
        <a class="nav-faces" href="{E(h("#faces"))}">{E(t["nav_faces"])} <span class="badge-new">{E(t["nav_faces_badge"])}</span></a>
        <a href="{E(h("#howto"))}">{E(t["nav_howto"])}</a>
        <a href="{E(h("#guides"))}">{E(t["nav_guides"])}</a>
        <a href="{E(h("#contact"))}">{E(t["nav_contact"])}</a>
        <a class="nav-sister" href="{E(colddip_home(lang))}" title="{E(t["nav_colddip_title"])}" rel="noopener" target="_blank">Cold Dip <span aria-hidden="true">❄</span></a>
      </nav>
      {store_btn}
      <details class="lang">
        <summary aria-label="{E(t["lang_label"])}"><img class="lang-flag" src="{flag_src(root, lang)}" alt="" width="18" height="13"><span>{E(LANG_NAME[lang])}</span></summary>
        {lang_panel(root, lang, here_rel, file_for_lang)}
      </details>
    </div>
  </header>"""


def footer(t, lang, root, here_rel, compact=False):
    def to(rel):
        return href_between(lang, here_rel, lang, rel)

    privacy_href = to(privacy_rel(lang))
    guides = " · ".join([
        f'<a href="{E(to(guide_rel(lang, "wear")))}">{E(t["g_wear_card"])}</a>',
        f'<a href="{E(to(guide_rel(lang, "rounds")))}">{E(t["g_rounds_card"])}</a>',
        f'<a href="{E(to(guide_rel(lang, "contrast")))}">{E(t["g_contrast_card"])}</a>',
        f'<a href="{E(to(seo_rel(lang)))}">{E(t["footer_seo"])}</a>',
    ])
    privacy_html = t["privacy"].replace(
        "{site}",
        f'<span data-privacy-site>{E(t["privacy_site"])}</span>',
    )
    extra = ""
    if not compact:
        extra = f'''      <p class="footer-guides">{E(t["footer_guides"])} {guides} · <a href="{E(privacy_href)}">{E(t["footer_privacy_link"])}</a> · <a href="{E(COLDDIP_SITE)}" rel="noopener" target="_blank">{E(t["footer_colddip"])}</a></p>
      <p class="privacy" data-counter-text="{E(t["privacy_counter"])}">{privacy_html}</p>
'''
    else:
        extra = f'''      <p class="privacy" data-counter-text="{E(t["privacy_counter"])}"><span data-privacy-site>{E(t["privacy_site"])}</span> · <a href="{E(privacy_href)}">{E(t["footer_privacy_link"])}</a></p>
'''
    mail_subj = "Heat Dip"
    return f"""  <footer class="footer">
    <div class="wrap">
      <div class="footer-top">
        <p>{E(t["footer_copy"])}</p>
        <address><a href="mailto:{EMAIL}?subject={E(mail_subj)}">{EMAIL}</a></address>
      </div>
{extra}    </div>
  </footer>"""


def scripts(root, with_devices=False):
    s = [
        f'<script src="{root}assets/js/config.js?v={JS_CONFIG_V}"></script>',
    ]
    if with_devices:
        s.append(f'<script src="{root}assets/js/devices.js?v={JS_DEVICES_V}"></script>')
        s.append(f'<script src="{root}assets/js/app.js?v={JS_APP_V}"></script>')
    s.append(f'<script src="{root}assets/js/lang.js?v={JS_LANG_V}"></script>')
    s.append(f'<script src="{root}assets/js/extras.js?v={JS_EXTRAS_V}"></script>')
    return "\n  ".join(s)


def pills(root, lang, here_rel):
    bits = []
    for l, name, *_ in LANGS:
        href = href_between(lang, here_rel, l, "")
        bits.append(
            f'<a class="pill" href="{E(href)}" hreflang="{l}" lang="{l}">'
            f'<img class="lang-flag" src="{flag_src(root, l)}" alt="" width="18" height="13">{E(name)}</a>'
        )
    return "\n".join(bits)


def faq_item(q, a):
    return f"""          <details>
            <summary><h3>{E(q)}</h3></summary>
            <p class="answer">{a}</p>
          </details>"""


def ld_software(t, lang):
    names = ["Heat Dip - Saunowanie", "Heat Dip"]
    if ALT_NAMES.get(lang) and ALT_NAMES[lang] not in ("Sauna", "Saunowanie"):
        names.append(ALT_NAMES[lang])
    if lang != "en":
        names.append("Sauna")
    data = {
        "@context": "https://schema.org",
        "@type": "SoftwareApplication",
        "name": "Heat Dip - Saunowanie",
        "alternateName": names[1:] or None,
        "applicationCategory": "HealthApplication",
        "operatingSystem": "Garmin Connect IQ",
        "offers": {
            "@type": "Offer",
            "price": "2.99",
            "priceCurrency": "USD",
            "availability": "https://schema.org/PreOrder",
            "description": t["price_small"],
        },
        "url": page_url(lang, ""),
        "isAccessibleForFree": False,
        "description": t["description"],
        "author": {
            "@type": "Person",
            "name": AUTHOR,
            "address": {
                "@type": "PostalAddress",
                "addressLocality": CITY,
                "addressCountry": "PL",
            },
        },
        "inLanguage": LANG_IDS,
        "featureList": [
            t["feat1_h"], t["feat2_h"], t["feat3_h"], t["feat4_h"], t["feat5_h"], t["feat6_h"],
        ],
    }
    if not data["alternateName"]:
        del data["alternateName"]
    return json.dumps(data, ensure_ascii=False, indent=2)


def ld_faq(t, lang):
    pairs = [
        ("faq_install_q", "faq_install_a"),
        ("faq_price_q", "faq_price_a"),
        ("faq_kpay_q", "faq_kpay_a"),
        ("faq_connect_q", "faq_connect_a"),
        ("faq_bodytemp_q", "faq_bodytemp_a"),
        ("faq_cal_q", "faq_cal_a"),
        ("faq_phone_q", "faq_phone_a"),
        ("faq_watches_q", "faq_watches_a"),
        ("faq_colddip_q", "faq_colddip_a"),
    ]
    ents = []
    for qk, ak in pairs:
        ents.append({
            "@type": "Question",
            "name": t[qk],
            "acceptedAnswer": {"@type": "Answer", "text": t[ak]},
        })
    return json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": ents}, ensure_ascii=False, indent=2)


def icon_svg(kind):
    paths = {
        "rounds": '<path d="M5 7h14"/><path d="M5 12h14"/><path d="M5 17h14"/><circle cx="9" cy="7" r="1.6" fill="currentColor" stroke="none"/><circle cx="12" cy="12" r="1.6" fill="currentColor" stroke="none"/><circle cx="15" cy="17" r="1.6" fill="currentColor" stroke="none"/>',
        "heart": '<path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2 4 4 0 0 1 7 2c0 5.6-7 10-7 10z"/>',
        "temp": '<path d="M10 13.5V6.2a2.2 2.2 0 1 1 4 0V13.5a3.5 3.5 0 1 1-4 0z"/><circle cx="12" cy="16.5" r="1.3" fill="currentColor" stroke="none"/>',
        "save": '<path d="M5 12l5 5L20 7"/>',
        "shield": '<path d="M12 3l8 3v6c0 5-3.4 8.4-8 9.5C7.4 20.4 4 17 4 12V6l8-3z"/>',
        "history": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    }
    return f'<svg viewBox="0 0 24 24" aria-hidden="true">{paths[kind]}</svg>'


def faces_section(t, lang, root):
    """Heat Dip Face – Sauna watch face (same layout as the watch-face band on Cold Dip)."""
    f = FACE_LISTINGS[lang]
    bullets = "\n".join(f"              <li>{E(b)}</li>" for b in f["bullets"])
    amount = t["price_amount"].replace("2.99", "3.99").replace("2,99", "3,99")
    vat = t["price_small"].split(" · ")[0]
    alt = "Heat Dip Face – Sauna: " + f["short"]
    return f"""    <section id="faces" class="faces-band">
      <div class="wrap faces-intro">
        <h2 class="sec-title">{E(t["nav_faces"])} <span class="badge-new">{E(t["nav_faces_badge"])}</span></h2>
      </div>
      <section id="face" class="face-panel">
        <div class="wrap">
          <div class="face-grid">
            <div class="face-copy">
              <h2 class="sec-title">Heat Dip Face – Sauna</h2>
              <p class="local-name">{E(f["short"])}</p>
              <p class="sec-lead">{E(f["intro"])}</p>
              <ul class="included-list face-bullets">
{bullets}
              </ul>
              <p class="face-price">{E(amount)} <small>{E(vat)}</small></p>
              <p class="price-note">{E(f["closing"])}</p>
              <p class="cta-row">
                <a class="btn" href="{FACE_STORE}" rel="noopener" target="_blank">{E(t["price_cta_store"])}</a>
              </p>
            </div>
            <figure class="face-hero-clip">
              <img src="{root}assets/img/face/heatdipface-sauna.gif?v={ASSET_V}" width="340" height="340" alt="{E(alt)}" loading="lazy" decoding="async">
            </figure>
          </div>
        </div>
      </section>
    </section>"""


def homepage(t, lang):
    root = "" if lang == "en" else "../"
    here_rel = ""
    def files(l):
        return ""
    og = f"{SITE_HOST}/assets/img/share/og-{lang}.jpg"
    shot_lang = "pl" if lang == "pl" else "en"
    g = f"{root}assets/img/gallery/{shot_lang}/venu"
    shot_note = t["sim_note"] if lang in ("en", "pl") else t["ph_note"]
    extra = f"""  <link rel="preload" as="image" type="image/webp" href="{g}/start.webp" fetchpriority="high">
  <script type="application/ld+json">
{ld_software(t, lang)}
  </script>
  <script type="application/ld+json">
{ld_faq(t, lang)}
  </script>"""
    head = head_common(t, lang, root, t["title"], t["description"], page_url(lang, ""), og, t["og_alt"], here_rel, files, extra=extra)

    # FAQ answers that contain a link
    wear_href = href_between(lang, "", lang, guide_rel(lang, "wear"))
    wear_a = t["faq_wear_a"].replace("{link}", f'<a href="{E(wear_href)}">{E(t["faq_wear_link"])}</a>')
    watches_a = E(t["faq_watches_a"]).replace(E(t["faq_watches_a"].split(".")[-1]) if False else "", "")  # just escape
    # simpler: escape then we already have no html in most answers; wear is special
    def A(s):
        return E(s)

    contrast_guide = href_between(lang, "", lang, guide_rel(lang, "contrast"))
    safe6 = E(t["safe6_p"])
    # add link if the English/translated text mentions the guide — keep plain, a separate link is in guides

    mail_notify = f"mailto:{EMAIL}?subject={html.escape('Heat Dip – notify me', quote=True)}"
    club_mail = f"mailto:{EMAIL}?subject={html.escape('Heat Dip – sauna club', quote=True)}&amp;body=Hi%20%C5%81ukasz%2C%0A%0A"
    contact_mail = f"mailto:{EMAIL}?subject={html.escape('Heat Dip – another watch or an idea', quote=True)}&amp;body=Hi%20%C5%81ukasz%2C%0A%0A"

    features = [
        ("rounds", "feat1_h", "feat1_p"),
        ("heart", "feat2_h", "feat2_p"),
        ("temp", "feat3_h", "feat3_p"),
        ("save", "feat4_h", "feat4_p"),
        ("shield", "feat5_h", "feat5_p"),
        ("history", "feat6_h", "feat6_p"),
    ]
    feat_html = "\n".join(
        f'''          <article class="card">
            <div class="icon">{icon_svg(ic)}</div>
            <h3>{E(t[hk])}</h3>
            <p>{E(t[pk])}</p>
          </article>'''
        for ic, hk, pk in features
    )
    steps = "\n            ".join(f"<li>{t[f'step{i}']}</li>" for i in range(1, 9))  # some contain <b>
    faqs = [
        faq_item(t["faq_install_q"], E(t["faq_install_a"])),
        faq_item(t["faq_price_q"], with_unlock(t["faq_price_a"])),
        faq_item(t["faq_kpay_q"], with_unlock(t["faq_kpay_a"])),
        faq_item(t["faq_connect_q"], E(t["faq_connect_a"])),
        faq_item(t["faq_bodytemp_q"], E(t["faq_bodytemp_a"])),
        faq_item(t["faq_wear_q"], wear_a if "<a " in wear_a else E(t["faq_wear_a"]).replace(E("{link}"), f'<a href="{E(wear_href)}">{E(t["faq_wear_link"])}</a>')),
        faq_item(t["faq_cal_q"], E(t["faq_cal_a"])),
        faq_item(t["faq_phone_q"], E(t["faq_phone_a"])),
        faq_item(t["faq_watches_q"], E(t["faq_watches_a"])),
        faq_item(t["faq_colddip_q"], E(t["faq_colddip_a"])),
    ]

    safety = []
    for i in range(1, 8):
        safety.append(f'''            <article class="safety-item">
              <h3>{E(t[f"safe{i}_h"])}</h3>
              <p>{E(t[f"safe{i}_p"])}</p>
            </article>''')

    included = "\n".join(f"              <li>{E(t[f'inc{i}'])}</li>" for i in range(1, 11))

    g1 = href_between(lang, "", lang, guide_rel(lang, "wear"))
    g2 = href_between(lang, "", lang, guide_rel(lang, "rounds"))
    g3 = href_between(lang, "", lang, guide_rel(lang, "contrast"))
    cd_home = COLDDIP_SITE if lang == "en" else COLDDIP_SITE + lang + "/"

    body = f"""<body>
  <div class="atmosphere" aria-hidden="true"></div>
  <a class="skip" href="#main">{E(t["skip"])}</a>
{header(t, lang, root, here_rel, files, "#notify", t["nav_cta_soon"], cta_soon=True)}

  <main id="main">
    <section class="hero">
      <div class="wrap hero-grid">
        <div class="hero-copy">
          <span class="badge" data-store-soon>{E(t["hero_badge"])}</span>
          <div class="hero-title"><h1>{E(t.get("full_name", "Heat Dip - Saunowanie"))}<span class="hero-keyword">{E(t["keyword"])}</span></h1></div>
          <p class="tagline">{E(t["hero_tagline"])}</p>
          <div class="cta-row">
            <a class="btn btn-xl" data-store-soon href="#notify"><span class="btn-main">{E(t["hero_cta_main"])}</span><small class="btn-sub">{E(t["hero_cta_sub"])}</small></a>
            <a class="btn btn-xl" data-store hidden href="#" rel="noopener" target="_blank"><span class="btn-main">{E(t["hero_cta_get"])}</span><small class="btn-sub">{E(t["hero_cta_sub"])}</small></a>
            <a class="btn btn-ghost" href="#price">{E(t["hero_cta_price"])}</a>
          </div>
          <p class="hero-proof"><a href="#sister">{E(t["hero_proof"])}</a></p>
          <p class="search-note">{E(t["hero_search"])}</p>
          <p class="byline">{E(t["hero_byline"])}</p>
        </div>
        <div class="gallery">
          <figure>
            <img src="{g}/start.webp" width="720" height="900" alt="{E(t["alt_start"])}" fetchpriority="high" decoding="async">
            <figcaption>{E(t["cap_start"])}</figcaption>
          </figure>
          <figure>
            <img src="{g}/sauna.webp" width="720" height="900" alt="{E(t["alt_sauna"])}" loading="lazy" decoding="async">
            <figcaption>{E(t["cap_sauna"])}</figcaption>
          </figure>
          <figure>
            <img src="{g}/summary.webp" width="720" height="900" alt="{E(t["alt_summary"])}" loading="lazy" decoding="async">
            <figcaption>{E(t["cap_summary"])}</figcaption>
          </figure>
        </div>
      </div>
      <div class="wrap"><p class="search-note">{E(shot_note)}</p></div>
    </section>

    <section id="sister" class="sister-band" aria-label="Cold Dip">
      <div class="wrap">
        <a class="sister-link" href="{E(cd_home)}" rel="noopener" target="_blank">
          <figure class="sister-mark">
            <img src="{root}assets/img/colddip-logo.webp" width="64" height="64" alt="Cold Dip" decoding="async">
          </figure>
          <div>
            <p class="sister-kicker">{E(t["sister_kicker"])}</p>
            <p class="sister-line">{E(t["sister_line"])}</p>
            <span class="btn btn-ghost">{E(t["sister_btn"])}</span>
          </div>
        </a>
      </div>
    </section>

{faces_section(t, lang, root)}

    <section id="features">
      <div class="wrap">
        <h2 class="sec-title">{E(t["feat_title"])}</h2>
        <p class="sec-lead">{E(t["feat_lead"])}</p>
        <div class="features">
{feat_html}
        </div>
        <div class="compat">
          <h3>{E(t["lang_h"])}</h3>
          <p>{E(t["lang_p"])}</p>
          <div class="pill-row">
{pills(root, lang, here_rel)}
          </div>
        </div>
        <div class="compat">
          <h3 data-compat-title data-compat-live="{E(t["compat_live"])}">{E(t["compat_h"])}</h3>
          <p>{E(t["compat_p"])}</p>
        </div>
      </div>
    </section>

    <section id="howto" class="howto" data-mfold="{E(t["howto_mfold"])}">
      <div class="wrap" id="faq">
        <h2 class="sec-title">{E(t["howto_title"])}</h2>
        <p class="sec-lead">{E(t["howto_lead"])}</p>
        <div class="howto-video">
          <div class="howto-steps">
            <h3>{E(t["step_h"])}</h3>
            <ol>
            {steps}
            </ol>
          </div>
        </div>
        <div class="faq">
{chr(10).join(faqs)}
        </div>
      </div>
    </section>

    <section id="watches"
      data-i18n-supported="{E(t["chk_supported"])}"
      data-i18n-copy="{E(t["chk_copy"])}"
      data-i18n-copied="{E(t["chk_copied"])}"
      data-i18n-gmail="{E(t["chk_gmail"])}"
      data-i18n-more="{E(t["chk_more"])}"
      data-i18n-not-found="{E(t["chk_not_found"])}"
      data-i18n-not-found-body="{E(t["chk_not_found_body"])}"
      data-i18n-legacy="{E(t["chk_legacy"])}"
      data-i18n-ask="{E(t["chk_ask"])}"
      data-i18n-ask-subject="{E(t["chk_ask_subject"])}"
      data-i18n-empty="{E(t["chk_empty"])}">
      <div class="wrap">
        <h2 class="sec-title">{E(t["watches_title"])}</h2>
        <p class="sec-lead">{E(t["watches_lead"])}</p>
        <div class="checker">
          <form role="search" action="#" method="get">
            <div class="checker-field">
              <label for="watch-q">{E(t["watches_label"])}</label>
              <input id="watch-q" name="q" type="search" autocomplete="off" spellcheck="false" placeholder="{E(t["watches_ph"])}">
            </div>
          </form>
          <div id="watch-results" class="watch-results" aria-live="polite"></div>
          <p class="chk-note">{E(t["watches_note"])}</p>
        </div>
      </div>
    </section>

    <section id="gallery">
      <div class="wrap">
        <h2 class="sec-title">{E(t["gallery_title"])}</h2>
        <p class="sec-lead">{E(t["gallery_lead"])}</p>
        <div class="gallery">
          <figure>
            <img src="{g}/start.webp" width="720" height="900" alt="{E(t["alt_start"])}" loading="lazy" decoding="async">
            <figcaption>{E(t["cap_start"])}</figcaption>
          </figure>
          <figure>
            <img src="{g}/sauna.webp" width="720" height="900" alt="{E(t["alt_sauna"])}" loading="lazy" decoding="async">
            <figcaption>{E(t["cap_sauna"])}</figcaption>
          </figure>
          <figure>
            <img src="{g}/cooling.webp" width="720" height="900" alt="{E(t["alt_cooling"])}" loading="lazy" decoding="async">
            <figcaption>{E(t["cap_cooling"])}</figcaption>
          </figure>
          <figure>
            <img src="{g}/temp.webp" width="720" height="900" alt="{E(t["alt_temp"])}" loading="lazy" decoding="async">
            <figcaption>{E(t["cap_temp"])}</figcaption>
          </figure>
          <figure>
            <img src="{g}/summary.webp" width="720" height="900" alt="{E(t["alt_summary"])}" loading="lazy" decoding="async">
            <figcaption>{E(t["cap_summary"])}</figcaption>
          </figure>
          <figure>
            <img src="{g}/endmenu.webp" width="720" height="900" alt="{E(t["alt_end"])}" loading="lazy" decoding="async">
            <figcaption>{E(t["cap_end"])}</figcaption>
          </figure>
        </div>
      </div>
    </section>

    <section id="safety" class="howto" data-mfold="{E(t["safety_mfold"])}">
      <div class="wrap">
        <div class="safety">
          <h2 class="sec-title">{E(t["safety_title"])}</h2>
          <p class="sec-lead">{E(t["safety_lead"])}</p>
          <div class="safety-list">
{chr(10).join(safety)}
          </div>
        </div>
      </div>
    </section>

    <section id="price" class="pro-band" data-mfold="{E(t["howto_mfold"])}">
      <div class="wrap">
        <div class="face-copy">
          <span class="badge" data-store-soon>{E(t["price_badge_soon"])}</span>
          <h2 class="sec-title">{E(t["price_title"])}</h2>
          <p class="local-name">{E(t["price_local"])}</p>
          <p class="sec-lead">{E(t["price_lead"])}</p>
          <p class="face-price">{E(t["price_amount"])} <small>{E(t["price_small"])}</small></p>
          <p class="cta-row">
            <a class="btn btn-pro" href="#notify">{E(t["price_cta_try"])}</a>
            <a class="btn" data-store hidden href="#">{E(t["price_cta_store"])}</a>
            <a class="btn btn-ghost" data-unlock hidden href="#">{E(t["price_cta_unlock"])}</a>
          </p>
          <p class="price-note">{with_unlock(t["price_how"])}</p>
          <h3>{E(t["inc_h"])}</h3>
          <ul class="included-list">
{included}
          </ul>
        </div>
      </div>
    </section>

    <section id="changelog" data-mfold="{E(t["log_mfold"])}">
      <div class="wrap">
        <h2 class="sec-title">{E(t["log_title"])}</h2>
        <p class="sec-lead">{E(t["log_lead"])}</p>
        <article class="card">
          <h3>{E(t["log_v"])}</h3>
          <p>{E(t["log_p"])}</p>
        </article>
      </div>
    </section>

    <section id="guides" class="guides">
      <div class="wrap">
        <h2 class="sec-title">{E(t["guides_title"])}</h2>
        <p class="sec-lead">{E(t["guides_lead"])}</p>
        <div class="features">
          <article class="card"><h3><a href="{E(g1)}">{E(t["g_wear_card"])}</a></h3><p>{E(t["g_wear_d"])}</p></article>
          <article class="card"><h3><a href="{E(g2)}">{E(t["g_rounds_card"])}</a></h3><p>{E(t["g_rounds_d"])}</p></article>
          <article class="card"><h3><a href="{E(g3)}">{E(t["g_contrast_card"])}</a></h3><p>{E(t["g_contrast_d"])}</p></article>
        </div>
      </div>
    </section>

    <section id="notify" class="request notify">
      <div class="wrap">
        <div class="request-box">
          <h2 class="sec-title">{E(t["notify_title"])}</h2>
          <p class="sec-lead">{E(t["notify_lead"])}</p>
          <form class="cd-form notify-form" data-cd-form="notify" novalidate
            data-msg-ok="{E(t["notify_ok"])}"
            data-msg-err="{E(t["notify_err"])}"
            data-msg-email="{E(t["notify_email_err"])}"
            data-msg-pick="{E(t["notify_pick"])}"
            data-msg-sending="{E(t["notify_sending"])}">
            <fieldset class="nf-platforms">
              <legend>{E(t["notify_legend"])}</legend>
              <label class="nf-chip"><input type="radio" name="platform" value="garmin" data-label="Garmin" checked><span>{E(t["notify_garmin"])}</span></label>
              <label class="nf-chip"><input type="radio" name="platform" value="apple" data-label="Apple Watch"><span>{E(t["notify_apple"])}</span></label>
              <label class="nf-chip"><input type="radio" name="platform" value="wearos" data-label="Wear OS"><span>{E(t["notify_wearos"])}</span></label>
              <label class="nf-chip"><input type="radio" name="platform" value="inny" data-label="Other"><span>{E(t["notify_other"])}</span></label>
            </fieldset>
            <div class="nf-fields">
              <label class="nf-field"><span>{E(t["notify_email"])}</span><input type="email" name="email" required autocomplete="email" inputmode="email" maxlength="254"></label>
              <label class="nf-field"><span>{E(t["notify_model"])}</span><input type="text" name="model" maxlength="120" autocomplete="off"></label>
            </div>
            <input class="nf-hp" type="text" name="website" tabindex="-1" autocomplete="off" aria-hidden="true">
            <button type="submit" class="btn nf-submit">{E(t["notify_btn"])}</button>
            <p class="nf-status" role="status" aria-live="polite"></p>
          </form>
          <p class="search-note nf-privacy">{E(t["notify_privacy"])} <a class="nf-mail" href="mailto:{EMAIL}?subject=Heat%20Dip%20%E2%80%93%20notify%20me">{EMAIL}</a></p>
        </div>
      </div>
    </section>

    <section id="clubs" class="clubs">
      <div class="wrap">
        <div class="clubs-box">
          <div class="clubs-copy">
            <h2 class="sec-title">{E(t["clubs_title"])}</h2>
            <p class="sec-lead">{E(t["clubs_lead"])}</p>
            <label class="share-label" for="club-text">{E(t["clubs_label"])}</label>
            <textarea id="club-text" class="share-text" rows="6" readonly>{E(t["clubs_text"])}</textarea>
            <p class="cta-row clubs-actions">
              <button type="button" class="btn" data-copy-target="club-text">{E(t["clubs_copy"])}</button>
              <a class="btn btn-ghost" href="{club_mail}">{E(t["clubs_write"])}</a>
            </p>
          </div>
          <div class="clubs-media">
            <a class="share-dl" href="{root}assets/img/share/og-{lang}.jpg" download="heatdip-{lang}-1200x630.jpg">
              <img src="{root}assets/img/share/og-{lang}.jpg" width="1200" height="630" alt="{E(t["og_alt"])}" loading="lazy" decoding="async">
              <span>{E(t["clubs_dl_og"])}</span>
            </a>
            <a class="share-dl share-dl-post" href="{root}assets/img/share/heatdip-post-{lang}.jpg" download="heatdip-post-{lang}.jpg">
              <img src="{root}assets/img/share/heatdip-post-{lang}.jpg" width="720" height="900" alt="{E(t["og_alt"])}" loading="lazy" decoding="async">
              <span>{E(t["clubs_dl_post"])}</span>
            </a>
          </div>
        </div>
        <div class="clubs-offers">
          <article class="card clubs-offer">
            <h3>{E(t["clubs_offer1_h"])}</h3>
            <p>{E(t["clubs_offer1_p"])}</p>
          </article>
        </div>
        <form class="cd-form club-form" data-cd-form="klub" novalidate
          data-msg-ok="{E(t["clubs_form_ok"])}"
          data-msg-err="{E(t["notify_err"])}"
          data-msg-email="{E(t["notify_email_err"])}"
          data-msg-pick=""
          data-msg-sending="{E(t["notify_sending"])}">
          <h3>{E(t["clubs_form_h"])}</h3>
          <input type="hidden" name="platform" value="klub">
          <div class="nf-fields">
            <label class="nf-field"><span>{E(t["notify_email"])}</span><input type="email" name="email" required autocomplete="email" inputmode="email" maxlength="254"></label>
            <label class="nf-field"><span>{E(t["clubs_form_club"])}</span><input type="text" name="model" maxlength="120" autocomplete="organization"></label>
          </div>
          <label class="nf-field nf-field-wide"><span>{E(t["clubs_form_msg"])}</span><textarea name="message" rows="3" maxlength="2000"></textarea></label>
          <input class="nf-hp" type="text" name="website" tabindex="-1" autocomplete="off" aria-hidden="true">
          <button type="submit" class="btn nf-submit">{E(t["clubs_form_btn"])}</button>
          <p class="nf-status" role="status" aria-live="polite"></p>
        </form>
      </div>
    </section>

    <section class="request" id="contact"
      data-i18n-copy="{E(t["chk_copy"])}"
      data-i18n-copied="{E(t["chk_copied"])}"
      data-i18n-gmail="{E(t["chk_gmail"])}">
      <div class="wrap">
        <div class="request-box">
          <h2 class="sec-title">{E(t["contact_title"])}</h2>
          <p class="sec-lead">{E(t["contact_lead"])}</p>
          <div class="interest-row">
            <a class="btn" href="#notify" data-notify-platform="apple">{E(t["contact_apple"])}</a>
            <a class="btn btn-ghost" href="#notify" data-notify-platform="inny">{E(t["contact_other"])}</a>
          </div>
          <div class="cta-row">
            <a class="btn btn-ghost" href="{contact_mail}">{E(t["contact_email"])}</a>
            <a class="btn btn-ghost" data-store hidden href="#" rel="noopener" target="_blank">{E(t["contact_review"])}</a>
          </div>
          <p class="search-note">{E(t["contact_note"])}</p>
        </div>
      </div>
    </section>
  </main>

{footer(t, lang, root, here_rel)}
  {scripts(root, with_devices=True)}
</body>
</html>"""
    return head + "\n" + body


def article_page(t, lang, title, description, h1, rel, og_type, crumbs, meta_line, body_html, related, cta=True):
    # depth: language folder + maybe subfolder
    # rel examples: "guides/foo.html", "privacy.html", "sauna-app-garmin/"
    depth_in_lang = rel.count("/")
    if lang == "en":
        root = "../" * depth_in_lang if depth_in_lang else "./"
        if rel.endswith("/"):
            root = "../"
    else:
        root = "../" * (depth_in_lang + 1)
        if rel.endswith("/"):
            # lang/slug/index.html → ../../
            root = "../../"

    def files(l):
        # map this kind of page into the other language
        return _rel_for_same_kind(rel, lang, l)

    og = f"{SITE_HOST}/assets/img/share/og-{lang}.jpg"
    canonical = page_url(lang, rel)
    ld = {
        "@context": "https://schema.org",
        "@type": "Article" if og_type == "article" else "WebPage",
        "headline": h1,
        "description": description,
        "inLanguage": lang,
        "datePublished": UPDATED,
        "dateModified": UPDATED,
        "author": {"@type": "Person", "name": AUTHOR},
        "publisher": {"@type": "Person", "name": AUTHOR},
        "mainEntityOfPage": canonical,
        "image": og,
    }
    extra = f'<script type="application/ld+json">\n{json.dumps(ld, ensure_ascii=False, indent=2)}\n  </script>'
    head = head_common(t, lang, root, title, description, canonical, og, t["og_alt"], rel, files, og_type=og_type, extra=extra)
    home = href_between(lang, rel, lang, "")
    related_html = ""
    if related:
        items = "".join(f'<li><a href="{E(href)}">{E(label)}</a></li>' for href, label in related)
        related_html = f'''      <nav class="guide-related" aria-label="{E(t["guide_more"])}">
        <h2>{E(t["guide_more"])}</h2>
        <ul>{items}</ul>
      </nav>'''
    cta_html = ""
    if cta:
        cta_html = f'''      <aside class="guide-cta">
        <h2>{E(t["guide_cta_h"])}</h2>
        <p>{E(t["guide_cta_p"])}</p>
        <p class="cta-row"><a class="btn" data-store-soon href="{E(home)}#notify">{E(t["hero_cta_main"])}</a> <a class="btn" data-store hidden href="#" rel="noopener" target="_blank">{E(t["hero_cta_get"])}</a> <a class="btn btn-ghost" href="{E(home)}">{E(t["guide_cta_about"])}</a></p>
      </aside>'''
    body = f"""<body>
  <div class="atmosphere" aria-hidden="true"></div>
  <a class="skip" href="#main">{E(t["skip"])}</a>
{header(t, lang, root, rel, files, home + "#notify", t["nav_cta_soon"], cta_soon=True)}
  <main id="main" class="guide-page">
    <article class="wrap">
      <p class="guide-crumbs">{crumbs}</p>
      <h1>{E(h1)}</h1>
      <p class="guide-meta">{meta_line}</p>
{body_html}
{cta_html}
{related_html}
    </article>
  </main>
{footer(t, lang, root, rel, compact=True)}
  {scripts(root, with_devices=False)}
</body>
</html>"""
    return head + "\n" + body


def _rel_for_same_kind(rel, src_lang, dst_lang):
    """Map a page rel in src_lang to the equivalent rel in dst_lang."""
    if rel == "":
        return ""
    if rel == privacy_rel(src_lang) or rel == PRIVACY_FILE.get(src_lang):
        return privacy_rel(dst_lang)
    if rel.rstrip("/") == SEO_SLUG.get(src_lang) or rel == seo_rel(src_lang):
        return seo_rel(dst_lang)
    for key in ("wear", "rounds", "contrast"):
        if rel == guide_rel(src_lang, key) or rel.endswith("/" + GUIDE_FILES[key][src_lang]) or rel == GUIDE_FILES[key][src_lang]:
            return guide_rel(dst_lang, key)
    # fallback: same filename under dst
    return rel


def render_guide(t, guides, lang, key):
    rel = guide_rel(lang, key)
    titles = {
        "wear": ("guide_wear_title", "guide_wear_desc", "guide_wear_h1"),
        "rounds": ("guide_rounds_title", "guide_rounds_desc", "guide_rounds_h1"),
        "contrast": ("guide_contrast_title", "guide_contrast_desc", "guide_contrast_h1"),
    }
    tk, dk, hk = titles[key]
    date = UPDATED_HUMAN.get(lang, UPDATED_HUMAN["en"])
    home = href_between(lang, rel, lang, "")
    crumbs = f'<a href="{E(home)}">{E(t["guide_crumbs_home"])}</a> › <a href="{E(home)}#guides">{E(t["guide_crumbs"])}</a>'
    related = []
    for other in ("wear", "rounds", "contrast"):
        if other == key:
            continue
        fname = GUIDE_FILES[other][lang]
        # same folder
        related.append((fname, t[{
            "wear": "g_wear_card", "rounds": "g_rounds_card", "contrast": "g_contrast_card"
        }[other]]))
    body = guides[key].strip()
    return article_page(
        t, lang, t[tk], t[dk], t[hk], rel, "article",
        crumbs, E(t["guide_by"]).replace("{date}", E(date)) if "{date}" not in E(t["guide_by"]) else t["guide_by"].replace("{date}", date),
        body, related, cta=True,
    )


def render_privacy(t, lang):
    rel = privacy_rel(lang)
    date = UPDATED_HUMAN.get(lang, UPDATED_HUMAN["en"])
    home = href_between(lang, rel, lang, "")
    crumbs = f'<a href="{E(home)}">{E(t["guide_crumbs_home"])}</a> › {E(t["footer_privacy_link"])}'
    sections = []
    for i in range(1, 7):
        sections.append(f"<h2>{E(t[f'priv_s{i}_h'])}</h2>\n<p>{with_unlock(t[f'priv_s{i}'])}</p>")
    sections.append(f"<p>{E(t['priv_contact'])}</p>")
    meta = t["priv_meta"].replace("{date}", date)
    return article_page(
        t, lang, t["priv_title"], t["priv_lead"], t["priv_h1"], rel, "website",
        crumbs, meta, "\n".join(sections), related=None, cta=False,
    )


def render_seo(t, lang):
    rel = seo_rel(lang)
    home = href_between(lang, rel, lang, "")
    crumbs = f'<a href="{E(home)}">{E(t["guide_crumbs_home"])}</a> › {E(t["footer_seo"])}'
    wear = href_between(lang, rel, lang, guide_rel(lang, "wear"))
    body = f"""
<p class="guide-lead">{E(t["seo_lead"])}</p>
<h2>{E(t["seo_for_h"])}</h2>
<p>{E(t["seo_for"])}</p>
<h2>{E(t["seo_see_h"])}</h2>
<p>{E(t["seo_see"])}</p>
<h2>{E(t["seo_connect_h"])}</h2>
<p>{E(t["seo_connect"])}</p>
<h2>{E(t["seo_install_h"])}</h2>
<p>{E(t["seo_install"])}</p>
<h2>{E(t["seo_price_h"])}</h2>
<p>{E(t["seo_price"])}</p>
<h2>{E(t["seo_safe_h"])}</h2>
<p>{E(t["seo_safe"])} <a href="{E(wear)}">{E(t["g_wear_card"])}</a></p>
<h2>{E(t["seo_cta_h"])}</h2>
<p>{E(t["seo_cta"])} <a href="{E(COLDDIP_SITE)}" rel="noopener" target="_blank">Cold Dip</a>.</p>
"""
    related = [
        (href_between(lang, rel, lang, guide_rel(lang, "wear")), t["g_wear_card"]),
        (href_between(lang, rel, lang, guide_rel(lang, "rounds")), t["g_rounds_card"]),
        (href_between(lang, rel, lang, guide_rel(lang, "contrast")), t["g_contrast_card"]),
    ]
    return article_page(
        t, lang, t["seo_title"], t["seo_lead"], t["seo_h1"], rel, "website",
        crumbs, E(t["hero_byline"]), body, related, cta=True,
    )


def render_en_redirect():
    return """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <title>Heat Dip</title>
  <meta name="robots" content="noindex">
  <link rel="canonical" href="https://lukaszpszenny.github.io/HeatDip/">
  <script>location.replace("../" + location.search + location.hash);</script>
  <meta http-equiv="refresh" content="0; url=../">
</head>
<body style="background:#140a07;color:#f8eee4;font-family:system-ui,sans-serif">
  <p style="padding:24px"><a href="../" style="color:#f0a15c">Heat Dip</a></p>
</body>
</html>
"""


def render_404(catalogs):
    # Multi-lang 404 like Cold Dip, with more translations filled in
    panel_items = []
    for lang, name, *_ in LANGS:
        href = f"{REPO_PATH}/" if lang == "en" else f"{REPO_PATH}/{lang}/"
        root = f"{REPO_PATH}/"
        panel_items.append(
            f'<li><a href="{href}" hreflang="{lang}" lang="{lang}">'
            f'<img class="lang-flag" src="{root}assets/flags/{LANG_FLAG[lang]}.png?v={FLAG_V}" alt="" width="18" height="13">{E(name)}</a></li>'
        )
    tmap = {}
    en = catalogs["en"]
    for lang in LANG_IDS:
        tt = catalogs.get(lang, en)
        tmap[lang] = [tt["nf_title"], tt["nf_msg"], tt["nf_back"]]
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <title>Heat Dip – page not found</title>
  <meta name="description" content="This page does not exist. Go back to the Heat Dip home page.">
  <meta name="robots" content="noindex">
  <meta name="theme-color" content="#140a07">
  <meta name="color-scheme" content="dark">
  <link rel="icon" href="{REPO_PATH}/assets/img/favicon.ico" sizes="any">
  <link rel="icon" type="image/png" href="{REPO_PATH}/assets/img/favicon-32.png" sizes="32x32">
  <link rel="stylesheet" href="{REPO_PATH}/assets/css/style.css?v={CSS_V}">
  <script>
  (function () {{
    var L = "en|pl|de|cs|sk|fi|nb|sv|es|ru|uk|da|fr|nl|hu|it|lt";
    var path = location.pathname;
    var rest = location.search + location.hash;
    var m = path.match(new RegExp("^/HeatDip/(?:(" + L + ")/)?HeatDip(?:/.*)?$", "i"));
    var e = path.match(/^\\/HeatDip\\/en(?:\\/(.*))?$/i);
    if (m) location.replace("/HeatDip/" + (m[1] && m[1].toLowerCase() !== "en" ? m[1].toLowerCase() + "/" : "") + rest);
    else if (e) location.replace("/HeatDip/" + (e[1] || "") + rest);
  }})();
  </script>
  <style>
    .nf {{ min-height: 100vh; display: flex; align-items: center; padding: 48px 0; }}
    .nf h1 {{ margin: 0 0 8px; }}
    .nf .tagline {{ margin: 0 0 24px; }}
    .nf .cta-row {{ display: flex; flex-wrap: wrap; gap: 12px; margin: 0 0 32px; }}
    .nf .lang-panel {{ position: static; display: grid; grid-template-columns: repeat(auto-fill, minmax(150px, 1fr)); gap: 6px; padding: 0; margin: 0; box-shadow: none; border: 0; background: none; max-height: none; width: auto; min-width: 0; max-width: none; }}
  </style>
</head>
<body>
  <div class="atmosphere" aria-hidden="true"></div>
  <main id="main" class="nf">
    <div class="wrap">
      <h1>Heat Dip</h1>
      <p class="tagline" id="nf-msg">This page does not exist.</p>
      <div class="cta-row">
        <a class="btn" id="nf-back" href="{REPO_PATH}/">Back to Heat Dip</a>
        <a class="btn btn-ghost" data-store-soon href="{REPO_PATH}/#notify">Connect IQ Store · Garmin</a>
      </div>
      <ul class="lang-panel" aria-label="Language">{''.join(panel_items)}</ul>
    </div>
  </main>
  <script src="{REPO_PATH}/assets/js/config.js?v={JS_CONFIG_V}"></script>
  <script src="{REPO_PATH}/assets/js/extras.js?v={JS_EXTRAS_V}"></script>
  <script>
  (function () {{
    var T = {json.dumps(tmap, ensure_ascii=False)};
    var m = location.pathname.match(/^\\/HeatDip\\/(pl|de|cs|sk|fi|nb|sv|es|ru|uk|da|fr|nl|hu|it|lt)(\\/|$)/i);
    if (!m) return;
    var l = m[1].toLowerCase();
    document.getElementById("nf-back").href = "/HeatDip/" + l + "/";
    var t = T[l];
    if (!t) return;
    document.documentElement.lang = l;
    document.title = t[0];
    document.getElementById("nf-msg").textContent = t[1];
    document.getElementById("nf-back").textContent = t[2];
  }})();
  </script>
</body>
</html>
"""
