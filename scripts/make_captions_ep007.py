"""English captions (SRT) for ep. 007, from the exact voice timeline + the spoken lines turned back into
written form (digits, names, tickers). Timing: graphics/motion/ep007_full.timeline.json (voice events).
Usage: python3 scripts/make_captions_ep007.py  ->  episodes/publish/007-captions-en.srt
"""
import json
import os
import re

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
R = [("December the fourth", "4 December"), ("December the fifth, twenty twenty-six", "5 December 2026"),
     ("December the fifth", "5 December"), ("December the second", "2 December"), ("December the third", "3 December"),
     ("December the first", "1 December"), ("September the sixteenth", "16 September"),
     ("forty-seven thousand five hundred dollars", "$47,500"), ("under forty-two thousand", "under $42,000"),
     ("Thirty-five minutes", "35 minutes"), ("more than two billion dollars", "more than $2 billion"),
     ("about four billion dollars", "about $4 billion"), ("three point two billion", "$3.2 billion"),
     ("June twenty twenty-two", "June 2022"), ("ten thousand dollars", "$10,000"), ("a hundred thousand.", "$100,000."),
     ("fell through fifty thousand", "fell through $50,000"), ("about a billion dollars", "about $1 billion"),
     ("roughly five minutes", "roughly 5 minutes"),
     ("Between forty-seven thousand and forty-two thousand dollars", "Between $47,000 and $42,000"),
     ("two point three six billion dollars", "$2.36 billion"),
     ("Four hundred and forty-eight thousand traders", "448,000 traders"),
     ("a fifty-two million dollar bet", "a $52 million bet"),
     ("forty-three thousand, one hundred and sixty-two dollars", "$43,162"),
     ("fifty-three thousand wallets", "53,000 wallets"), ("two days", "2 days"),
     ("more than seven billion dollars", "more than $7 billion"), ("Over eight hundred thousand positions", "Over 800,000 positions"),
     ("four hundred and fifty million dollars", "$450 million"), ("Two hundred and fifty million", "$250 million"),
     ("Two hundred million", "$200 million"), ("Blockchain dot com", "Blockchain.com"),
     ("sixty thousand dollars", "$60,000"), ("seventy-four percent", "74%"), ("Seventy-four cents", "74 cents"),
     ("twelve hours", "12 hours"), ("eighty-seven percent", "87%"), ("Twenty-five million dollars", "$25 million"),
     ("five hundred and seventy-five bitcoin", "575 bitcoin"), ("A hundred and fifty", "150"),
     ("five days old", "5 days old"), ("eight hundred and fifty-two thousand five hundred bitcoin", "852,500 bitcoin"),
     ("about sixty-four billion dollars", "about $64 billion"), ("more than twenty-five billion dollars", "more than $25 billion"),
     ("about four hundred and thirty million dollars", "about $430 million"), ("about fifteen percent", "about 15%"),
     ("a hundred thousand coins", "100,000 coins"), ("seven hundred and fifteen million dollars", "$715 million"),
     ("another five hundred and thirty-five million", "another $535 million"),
     ("eight thousand and fifty-seven bitcoin", "8,057 bitcoin"), ("About four hundred and eighteen million dollars", "About $418 million"),
     ("From a hundred thousand dollars, to sixty thousand", "From $100,000 to $60,000"),
     ("five hundred and two bitcoin", "502 bitcoin"), ("twenty twenty-two", "2022"),
     ("about fifteen thousand four hundred dollars each", "about $15,400 each"),
     ("about fifty-five million dollars", "about $55 million"), ("near forty thousand", "near $40,000"),
     ("near seventy-five thousand", "near $75,000"), ("ninety percent probability", "90% probability"),
     ("eighty percent", "80%"), ("roughly zero percent", "roughly 0%"), ("British Hodl", "British HODL"),
     ("Its title: Sold my Bitcoin.", "Its title: \"Sold my Bitcoin.\""),
     ("one point six million dollars", "$1.6 million"), ("a six point six million dollar position", "a $6.6M position"),
     ("more than three hundred thousand times", "more than 300,000 times"),
     ("he wrote: shorts closed at forty-three thousand five hundred. Now long.", "he wrote: \"Shorts closed $43,500. Now long.\""),
     ("a twelve-hour clock", "a 12-hour clock"), ("the last two years", "the last 2 years"),
     ("more than a hundred and twenty thousand bitcoin", "more than 120,000 bitcoin"),
     ("Thirty-five minutes.", "35 minutes.")]
TEXT = {}
for d in json.load(open(os.path.join(ROOT, "sound/ep007/ep007_lines.json"))):
    t = d["text"]
    for a, b in R:
        t = t.replace(a, b)
    TEXT[d["id"]] = t
TL = json.load(open(os.path.join(ROOT, "graphics/motion/ep007_full.timeline.json")))
OUT = os.path.join(ROOT, "episodes/publish/007-captions-en.srt")
MAX = 84


def _balanced(p):
    """Split a long sentence into the fewest pieces <= MAX, cutting at commas/colons when close to the
    balanced point, otherwise at a space; no short widows."""
    words = p.split(" ")
    k = -(-len(p) // MAX)
    while True:
        target = len(p) / k
        out, cur = [], ""
        for w in words:
            cand = (cur + " " + w).strip()
            if cur and len(cand) > target + 12 and len(out) < k - 1:
                out.append(cur)
                cur = w
            elif cur and cur.endswith((",", ":", ";")) and len(cur) >= target * 0.7 and len(out) < k - 1:
                out.append(cur)
                cur = w
            else:
                cur = cand
        out.append(cur)
        if all(len(x) <= MAX for x in out):
            return out
        k += 1


def chunks(text):
    parts = re.split(r"(?<=[.!?\"])\s+(?=[A-Z\"])", text.strip())
    out = []
    for p in parts:
        out += _balanced(p) if len(p) > MAX else [p]
    merged = []
    for c in out:
        if merged and len(merged[-1]) + 1 + len(c) <= MAX and (len(c) < 30 or len(merged[-1]) < 30):
            merged[-1] = merged[-1] + " " + c
        else:
            merged.append(c)
    return merged


def ts(t):
    t = max(0.0, t)
    h, r = divmod(int(round(t * 1000)), 3600000)
    m, r = divmod(r, 60000)
    s, ms = divmod(r, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def main():
    voices = [e for e in TL["events"] if e["kind"] == "voice"]
    cues = []
    for e in voices:
        text = TEXT[e["id"]]
        cs = chunks(text)
        total = sum(len(c) for c in cs)
        t = e["t"]
        for c in cs:
            d = e["dur"] * len(c) / total
            cues.append((t, t + d, c))
            t += d
    # no overlaps, small gap
    fixed = []
    for i, (a, b, c) in enumerate(cues):
        if i + 1 < len(cues):
            b = min(b, cues[i + 1][0] - 0.04)
        fixed.append((a, max(b, a + 0.6), c))
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w") as f:
        for i, (a, b, c) in enumerate(fixed, 1):
            f.write(f"{i}\n{ts(a)} --> {ts(b)}\n{c}\n\n")
    print(len(fixed), "cues ->", OUT)


if __name__ == "__main__":
    main()
