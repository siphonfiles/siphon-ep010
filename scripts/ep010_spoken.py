"""Written script -> spoken lines for ZONOS (numbers, dates, acronyms in words). Writes ep010_lines.json + 2 parts."""
import json
L = json.load(open("sound/ep010/ep010_written.json"))
R = [("December 2026", "December twenty twenty-six"), ("March 2026", "March twenty twenty-six"),
     ("February 2026", "February twenty twenty-six"), ("In 2024", "In twenty twenty-four"),
     ("by 2029", "by twenty twenty-nine"), ("BIP 360", "B I P three sixty"), ("NIST", "Nist")]
out = []
for x in L:
    t = x["text"]
    for a, b in R: t = t.replace(a, b)
    out.append({"id": x["id"], "text": t, "thomas": False})
json.dump(out, open("sound/ep010/ep010_lines.json", "w"), indent=1, ensure_ascii=False)
h = len(out) // 2
json.dump(out[:h], open("sound/ep010/ep010_lines_p1.json", "w"), indent=1, ensure_ascii=False)
json.dump(out[h:], open("sound/ep010/ep010_lines_p2.json", "w"), indent=1, ensure_ascii=False)
import re
for x in out:
    if re.search(r"\d", x["text"]): print("DIGIT", x["id"], x["text"])
