import json
from pathlib import Path
import sys
sys.path.insert(0, "/workspace/heatdip-site/tools")
from i18n.en import T as EN

def emit(lang, T, GUIDES, path=None):
    miss = sorted(set(EN) - set(T))
    extra = sorted(set(T) - set(EN))
    if miss or extra:
        raise SystemExit(f"{lang} MISSING {miss[:12]} ({len(miss)}) EXTRA {extra[:8]}")
    for k, v in GUIDES.items():
        if len(v.strip()) < 400:
            raise SystemExit(f"{lang} guide {k} too short: {len(v)}")
    path = path or Path(f"/workspace/heatdip-site/tools/i18n/{lang}.py")
    lines = [f"# {lang} copy for the Heat Dip website.\n", "T = {\n"]
    for k, v in T.items():
        lines.append(f"    {json.dumps(k, ensure_ascii=False)}: {json.dumps(v, ensure_ascii=False)},\n")
    lines.append("}\n\nGUIDES = {\n")
    for k, v in GUIDES.items():
        lines.append(f"    {json.dumps(k, ensure_ascii=False)}: {json.dumps(v, ensure_ascii=False)},\n")
    lines.append("}\n")
    path.write_text("".join(lines), encoding="utf-8")
    print(f"wrote {lang}.py {len(T)} keys")
