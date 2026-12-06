"""Written script -> spoken lines for ZONOS (numbers, acronyms, names spelled for the ear)."""
import json, re
L = json.load(open("sound/ep010/ep010_written.json"))
R = [("ic3.gov", "I C three dot gov"), ("FBI", "F B I"), ("VIP", "V I P"), ("US Justice", "U S Justice"),
     ("Chen Zhi", "Chen Jee"), ("Phnom Penh", "Nom Pen")]
out = []
for x in L:
    t = x["text"]
    for a, b in R: t = t.replace(a, b)
    out.append({"id": x["id"], "text": t, "thomas": False})
json.dump(out, open("sound/ep010/ep010_lines.json", "w"), indent=1, ensure_ascii=False)
h = len(out) // 2
json.dump(out[:h], open("sound/ep010/ep010_lines_p1.json", "w"), indent=1, ensure_ascii=False)
json.dump(out[h:], open("sound/ep010/ep010_lines_p2.json", "w"), indent=1, ensure_ascii=False)
for x in out:
    if re.search(r"\d", x["text"]): print("DIGIT", x["id"], x["text"])
    if not x["text"].rstrip().endswith((".", "?", "!", '"', ".\"", "?\"")): print("END", x["id"], x["text"])
