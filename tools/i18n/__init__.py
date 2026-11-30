from .en import T as EN, GUIDES as EN_GUIDES

CATALOG = {"en": EN}
GUIDES = {"en": EN_GUIDES}

def _load():
    import importlib
    for lang in ("pl", "de", "cs", "sk", "fi", "nb", "sv", "es", "ru", "uk", "da", "fr", "nl", "hu", "it", "lt"):
        try:
            mod = importlib.import_module(f".{lang}", __name__)
        except ModuleNotFoundError:
            continue
        CATALOG[lang] = mod.T
        GUIDES[lang] = mod.GUIDES

_load()

def get(lang):
    if lang not in CATALOG:
        raise KeyError(f"missing catalog: {lang}")
    return CATALOG[lang]

def guides(lang):
    if lang not in GUIDES:
        raise KeyError(f"missing guides: {lang}")
    return GUIDES[lang]
