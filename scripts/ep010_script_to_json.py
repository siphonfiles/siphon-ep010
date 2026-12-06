"""Script md -> written lines JSON (for LanguageTool / readability). Usage: python scripts/ep010_script_to_json.py"""
import json, re
L = []
for ln in open("episodes/010-quantum-bitcoin.md", encoding="utf-8"):
    m = re.match(r"^([a-z][0-9]+)\. (.+)$", ln.strip())
    if m: L.append({"id": m.group(1), "text": m.group(2)})
json.dump(L, open("sound/ep010/ep010_written.json", "w"), indent=1, ensure_ascii=False)
print(len(L), "lines")
