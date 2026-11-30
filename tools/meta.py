# Shared site metadata for Heat Dip. Not user-facing copy.
SITE_HOST = "https://lukaszpszenny.github.io/HeatDip"
REPO_PATH = "/HeatDip"
EMAIL = "lukasz.pszenny@gmail.com"
AUTHOR = "Łukasz Pszenny"
CITY = "Bydgoszcz"
COUNTRY = "Poland"
YEAR = "2026"
UPDATED = "2026-11-30"
UPDATED_HUMAN = {
    "en": "30 Nov 2026",
    "pl": "30 listopada 2026",
    "de": "30. November 2026",
    "cs": "30. listopadu 2026",
    "sk": "30. novembra 2026",
    "hu": "2026. november 30.",
    "es": "30 de noviembre de 2026",
    "fi": "30. marraskuuta 2026",
    "sv": "30 november 2026",
    "nb": "30. november 2026",
    "ru": "30 ноября 2026",
    "uk": "30 листопада 2026",
    "lt": "2026 m. lapkričio 30 d.",
    "da": "30. november 2026",
    "fr": "30 novembre 2026",
    "nl": "30 november 2026",
    "it": "30 novembre 2026",
}
COLDDIP_SITE = "https://lukaszpszenny.github.io/ColdDip/"
COLDDIP_STORE = "https://apps.garmin.com/en-US/apps/b386c269-1eec-45a3-be73-6c3a3b51d8b0"
UNLOCK_URL = "https://kzl.io/heat-dip"
UNLOCK_LABEL = "kzl.io/heat-dip"
ASSET_V = "20261130a"
FLAG_V = "20261127l"
CSS_V = "20261130a"
JS_CONFIG_V = "20261130a"
JS_DEVICES_V = "20261124p"
JS_APP_V = "20261130a"
JS_LANG_V = "20261130a"
JS_EXTRAS_V = "20261130a"

# lang, native name, flag file (without ext), og locale
LANGS = [
    ("en", "English", "gb", "en_US"),
    ("pl", "Polski", "pl", "pl_PL"),
    ("de", "Deutsch", "de", "de_DE"),
    ("cs", "Čeština", "cz", "cs_CZ"),
    ("sk", "Slovenčina", "sk", "sk_SK"),
    ("fi", "Suomi", "fi", "fi_FI"),
    ("nb", "Norsk", "no", "nb_NO"),
    ("sv", "Svenska", "se", "sv_SE"),
    ("es", "Español", "es", "es_ES"),
    ("ru", "Русский", "ru", "ru_RU"),
    ("uk", "Українська", "ua", "uk_UA"),
    ("da", "Dansk", "dk", "da_DK"),
    ("fr", "Français", "fr", "fr_FR"),
    ("nl", "Nederlands", "nl", "nl_NL"),
    ("hu", "Magyar", "hu", "hu_HU"),
    ("it", "Italiano", "it", "it_IT"),
    ("lt", "Lietuvių", "lt", "lt_LT"),
]
LANG_IDS = [x[0] for x in LANGS]
LANG_NAME = {x[0]: x[1] for x in LANGS}
LANG_FLAG = {x[0]: x[2] for x in LANGS}
LANG_LOCALE = {x[0]: x[3] for x in LANGS}

# Folder for guides in each language (same pattern as Cold Dip)
GUIDE_DIR = {
    "en": "guides",
    "pl": "poradnik",
    "de": "ratgeber",
    "cs": "pruvodce",
    "sk": "sprievodca",
    "fi": "oppaat",
    "nb": "guider",
    "sv": "guider",
    "es": "guias",
    "ru": "sovety",
    "uk": "porady",
    "da": "guider",
    "fr": "guides",
    "nl": "gidsen",
    "hu": "utmutatok",
    "it": "guide",
    "lt": "gidai",
}

# Filenames for the three guides
GUIDE_FILES = {
    "wear": {
        "en": "can-you-wear-garmin-in-sauna.html",
        "pl": "czy-mozna-nosic-garmina-w-saunie.html",
        "de": "garmin-in-der-sauna-tragen.html",
        "cs": "lze-nosit-garmin-v-saune.html",
        "sk": "mozno-nosit-garmin-v-saune.html",
        "fi": "voiko-garmia-kayttaa-saunassa.html",
        "nb": "kan-man-ha-pa-seg-garmin-i-badstuen.html",
        "sv": "kan-man-ha-garmin-i-bastun.html",
        "es": "se-puede-llevar-garmin-en-la-sauna.html",
        "ru": "mozhno-li-nosit-garmin-v-saune.html",
        "uk": "chy-mozhna-nosyty-garmin-u-sauni.html",
        "da": "kan-man-have-garmin-paa-i-saunaen.html",
        "fr": "peut-on-porter-une-garmin-au-sauna.html",
        "nl": "kun-je-een-garmin-dragen-in-de-sauna.html",
        "hu": "lehet-e-garmint-viselni-a-szaunaban.html",
        "it": "si-puo-indossare-il-garmin-in-sauna.html",
        "lt": "ar-galima-deveti-garmin-pirtyje.html",
    },
    "rounds": {
        "en": "sauna-rounds-and-breaks.html",
        "pl": "rundy-i-przerwy-w-saunie.html",
        "de": "saunarunden-und-pausen.html",
        "cs": "kola-a-pauzy-v-saune.html",
        "sk": "kola-a-prestavky-v-saune.html",
        "fi": "saunakierrokset-ja-tauot.html",
        "nb": "saunarunder-og-pauser.html",
        "sv": "bastuvarv-och-raster.html",
        "es": "rondas-y-pausas-en-la-sauna.html",
        "ru": "raundy-i-pauzy-v-saune.html",
        "uk": "raundy-i-perervy-u-sauni.html",
        "da": "saunarunder-og-pauser.html",
        "fr": "tours-de-sauna-et-pauses.html",
        "nl": "saunarondes-en-pauzes.html",
        "hu": "szaunakörök-es-szunetek.html",
        "it": "giri-e-pause-in-sauna.html",
        "lt": "pirties-ratai-ir-pertraukos.html",
    },
    "contrast": {
        "en": "sauna-and-ice-dip.html",
        "pl": "sauna-i-przerebel.html",
        "de": "sauna-und-eisbaden.html",
        "cs": "sauna-a-otuzovani.html",
        "sk": "sauna-a-otuzovanie.html",
        "fi": "sauna-ja-avanto.html",
        "nb": "badstue-og-isbading.html",
        "sv": "bastu-och-vinterbad.html",
        "es": "sauna-y-bano-de-hielo.html",
        "ru": "sauna-i-morzhevanie.html",
        "uk": "sauna-i-morzhuvannya.html",
        "da": "sauna-og-vinterbad.html",
        "fr": "sauna-et-bain-froid.html",
        "nl": "sauna-en-ijsbad.html",
        "hu": "szauna-es-jeges-furdes.html",
        "it": "sauna-e-bagno-di-ghiaccio.html",
        "lt": "pirtis-ir-dziemos-maudynes.html",
    },
}

SEO_SLUG = {
    "en": "sauna-app-garmin",
    "pl": "aplikacja-do-sauny-garmin",
    "de": "sauna-app-garmin",
    "cs": "sauna-aplikace-garmin",
    "sk": "sauna-aplikacia-garmin",
    "fi": "sauna-sovellus-garmin",
    "nb": "sauna-app-garmin",
    "sv": "bastu-app-garmin",
    "es": "app-sauna-garmin",
    "ru": "prilozhenie-sauna-garmin",
    "uk": "zastosunok-sauna-garmin",
    "da": "sauna-app-garmin",
    "fr": "appli-sauna-garmin",
    "nl": "sauna-app-garmin",
    "hu": "szauna-alkalmazas-garmin",
    "it": "app-sauna-garmin",
    "lt": "pirties-programa-garmin",
}

PRIVACY_FILE = {
    "en": "privacy.html",
    "pl": "prywatnosc.html",
    "de": "datenschutz.html",
    "cs": "soukromi.html",
    "sk": "sukromie.html",
    "fi": "tietosuoja.html",
    "nb": "personvern.html",
    "sv": "integritet.html",
    "es": "privacidad.html",
    "ru": "konfidencialnost.html",
    "uk": "pryvatnist.html",
    "da": "privatliv.html",
    "fr": "confidentialite.html",
    "nl": "privacy.html",
    "hu": "adatvedelem.html",
    "it": "privacy.html",
    "lt": "privatumas.html",
}

# Localized brand subtitle used in schema / title where natural
ALT_NAMES = {
    "en": "Sauna",
    "pl": "Saunowanie",
    "de": "Sauna",
    "cs": "Saunování",
    "sk": "Saunovanie",
    "fi": "Sauna / löyly",
    "nb": "Badstue",
    "sv": "Bastu",
    "es": "Sauna",
    "ru": "Сауна",
    "uk": "Сауна",
    "da": "Sauna",
    "fr": "Sauna",
    "nl": "Sauna",
    "hu": "Szauna",
    "it": "Sauna",
    "lt": "Pirtis",
}


def lang_prefix(lang):
    """URL path from site root to this language home, with trailing slash for non-EN."""
    return "" if lang == "en" else f"{lang}/"


def root_prefix(lang, depth=0):
    """Relative path from a page up to the site root."""
    if lang == "en":
        return "../" * depth if depth else "./"
    # language pages live one extra directory down
    return "../" * (depth + 1)


def page_url(lang, rel=""):
    """Absolute URL for a page. rel is path after the language home (no leading slash)."""
    base = SITE_HOST + "/" + lang_prefix(lang)
    if not rel:
        return base
    return base + rel


def guide_rel(lang, key):
    return f"{GUIDE_DIR[lang]}/{GUIDE_FILES[key][lang]}"


def seo_rel(lang):
    return f"{SEO_SLUG[lang]}/"


def privacy_rel(lang):
    return PRIVACY_FILE[lang]


def href_between(from_lang, from_rel, to_lang, to_rel):
    """Relative href from one page to another."""
    # Compute posix-like relative path from from_dir to to_path
    def parts(lang, rel):
        segs = []
        if lang != "en":
            segs.append(lang)
        if rel:
            segs.extend(rel.strip("/").split("/"))
        # if rel ends with / it's a directory index
        return segs

    src = parts(from_lang, from_rel)
    # directory of the source file
    if from_rel.endswith("/") or from_rel == "":
        src_dir = src
    else:
        src_dir = src[:-1]
    dst = parts(to_lang, to_rel)
    if to_rel.endswith("/") or to_rel == "":
        dst = dst + ["index.html"] if False else dst  # keep clean directory URLs
        # emit directory path with trailing slash
        target_is_dir = True
    else:
        target_is_dir = False

    # climb up
    up = "/".join([".."] * len(src_dir))
    down = "/".join(dst)
    if not up:
        result = down if down else "./"
    elif not down:
        result = up + "/"
    else:
        result = up + "/" + down
    if target_is_dir and result and not result.endswith("/"):
        result += "/"
    if result == "":
        result = "./"
    return result
