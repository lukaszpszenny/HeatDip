import json
from pathlib import Path
import sys
sys.path.insert(0, "/workspace/heatdip-site/tools")
from i18n.en import T as EN

def dump(lang, T, GUIDES):
    miss = sorted(set(EN) - set(T))
    extra = sorted(set(T) - set(EN))
    if miss:
        raise SystemExit(f"{lang} MISSING {len(miss)}: {miss[:15]}")
    if extra:
        raise SystemExit(f"{lang} EXTRA {extra[:10]}")
    for k, v in GUIDES.items():
        if len(v.strip()) < 800:
            raise SystemExit(f"{lang} guide {k} too short: {len(v)}")
    path = Path(f"/workspace/heatdip-site/tools/i18n/{lang}.py")
    lines = [f"# {lang} copy for the Heat Dip website.\n", "T = {\n"]
    for k, v in T.items():
        lines.append(f"    {json.dumps(k, ensure_ascii=False)}: {json.dumps(v, ensure_ascii=False)},\n")
    lines.append("}\n\nGUIDES = {\n")
    for k, v in GUIDES.items():
        lines.append(f"    {json.dumps(k, ensure_ascii=False)}: {json.dumps(v, ensure_ascii=False)},\n")
    lines.append("}\n")
    path.write_text("".join(lines), encoding="utf-8")
    print(f"wrote {lang} ({len(T)} keys)")
