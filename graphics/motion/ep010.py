"""Episode 010 (quantum computers explained, and what they mean for Bitcoin) visuals, cut to the sound timeline
from sound/ep010/ep010_mix.py. Flat 2D cartoon: the 39 character-B illustrations + cartoon code graphics.
Thomas's voice only, never on screen (owner, 6 Dec 2026). No design or illustration is used twice.

Usage:
  python3 ep010.py <timeline.json> <audio|none> <out.mp4> [--still T out.png ...] [--from S --to E]
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import engine  # noqa: E402
import scenes_ep010 as Q  # noqa: E402

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
Q.ILL_DIR = os.path.join(ROOT, "illustrations", "ep010", "img")

SRC_WILLOW = "Google Quantum AI · Willow · Dec 2024"
SRC_EST = "Google Quantum AI · arXiv 2603.28846 · Mar 2026"
SRC_TODAY = "arXiv 2606.14484 · public hardware records, 2026"
SRC_GLASS = "Glassnode 6.0M · Project Eleven 6.9M · exposed public keys"
SRC_RACE = "NIST FIPS 203–205 · Google · BIP-360 (draft) · J. Heilman"


def build(tl):
    ev = tl["events"]
    v = {e["id"]: (e["t"], e["t"] + e["dur"]) for e in ev if e["kind"] == "voice"}
    cards = [e["t"] for e in ev if e["kind"] == "card"]
    total = tl["total"]
    T = []

    def s(i):
        return v[i][0]

    def e(i):
        return v[i][1]

    def frac(i, f):
        return v[i][0] + f * (v[i][1] - v[i][0])

    def add(a, b, fn, **p):
        T.append((a, b, fn, p))

    def IM(a, b, name, move="in", **p):
        add(a, b, Q.toon_img, name=name, move=move, **p)

    # ---------------- COLD OPEN ----------------
    IM(0, s("c2"), "s01_coin_flip", "in")
    add(s("c2"), s("c3"), Q.coin_question)
    IM(s("c3"), s("c4"), "s02_magnifier_atoms", "in", tag="VERY SMALL THINGS")
    IM(s("c4"), s("c5"), "s03_claw_coin", "out")
    IM(s("c5"), cards[0], "s04_quantum_machine", "in")
    add(cards[0], s("c6"), Q.title_toon)
    add(s("c6"), cards[1], Q.narrator_card)

    # ---------------- 1 · THE MYTH ----------------
    add(cards[1], s("m1"), Q.chapter_toon, n=1, title="The myth", kicker="IS IT JUST FASTER?")
    IM(s("m1"), s("m3"), "s05_rocket_myth", "in", tag="\"A MUCH FASTER COMPUTER\"", tag_at=2.2)
    IM(s("m3"), s("m4"), "s06_sofa_laptop", "left", tag="YOUR LAPTOP WINS", tag_col=Q.GREEN, tag_at=2.5)
    IM(s("m4"), frac("m4", 0.42), "s07_boat_motorway", "right")
    IM(frac("m4", 0.42), cards[2], "s08_boat_island", "in", tag="ONLY A BOAT GETS HERE", tag_at=1.2)

    # ---------------- 2 · BITS ----------------
    add(cards[2], s("b1"), Q.chapter_toon, n=2, title="Bits", kicker="HOW YOUR LAPTOP THINKS")
    IM(s("b1"), s("b2"), "s09_tiny_switches", "in", tag="BILLIONS OF TINY SWITCHES", tag_at=1.0)
    add(s("b2"), s("b4"), Q.bits_row, at2=s("b3") - s("b2"))
    IM(s("b4"), cards[3], "s10_coin_on_table", "in", tag="HEADS OR TAILS", tag_at=1.0)

    # ---------------- 3 · QUBITS ----------------
    add(cards[3], s("q1"), Q.chapter_toon, n=3, title="Qubits", kicker="THE SPINNING COIN")
    add(s("q1"), s("q3"), Q.coin_spin, spin_at=0.4, blend_at=frac("q2", 0.15) - s("q1"))
    b0 = s("q3")
    add(b0, frac("q4", 0.45), Q.doubling, at=(0.3, frac("q3", 0.45) - b0, frac("q3", 0.75) - b0),
        big_at=s("q4") - b0 + 1.2)
    IM(frac("q4", 0.45), e("q4") + 0.3, "s11_space_coins", "in", tag="MORE THAN ATOMS IN THE UNIVERSE", tag_at=0.4)
    IM(e("q4") + 0.3, s("q6"), "s12_many_arms_doors", "right", tag="\"ALL OF THEM AT ONCE?\"", tag_at=0.8)
    IM(s("q6"), cards[4], "s13_peek_coin", "in", tag="BUT THERE'S A CATCH", tag_col=Q.PINK, tag_at=0.3)

    # ---------------- 4 · LOOKING ----------------
    add(cards[4], s("l1"), Q.chapter_toon, n=4, title="Looking", kicker="MEASUREMENT")
    add(s("l1"), s("l3"), Q.collapse, fall_at=0.9)
    IM(s("l3"), s("l4"), "s14_lottery_drum", "in", tag="ONE RANDOM ANSWER", tag_at=2.5)
    add(s("l4"), s("l5"), Q.memory_compare, at2=frac("l4", 0.5) - s("l4"))
    add(s("l5"), cards[5], Q.two_tricks)

    # ---------------- 5 · ENTANGLEMENT ----------------
    add(cards[5], s("e2"), Q.chapter_toon, n=5, title="Entanglement", kicker="TRICK ONE")
    add(s("e2"), s("e3"), Q.entangled, land_at=frac("e2", 0.6) - s("e2"))
    IM(s("e3"), s("e4"), "s15_linked_coins_hills", "in", tag="ONE SYSTEM, EVEN APART", tag_at=2.0)
    IM(s("e4"), cards[6], "s16_coin_web_city", "out", tag="HUGE CONNECTED PATTERNS", tag_at=1.0)

    # ---------------- 6 · INTERFERENCE ----------------
    add(cards[6], s("i2"), Q.chapter_toon, n=6, title="Interference", kicker="TRICK TWO")
    IM(s("i2"), frac("i2", 0.22), "s17_pond_ripples", "in")
    add(frac("i2", 0.22), s("i3"), Q.waves, at2=frac("i2", 0.62) - frac("i2", 0.22))
    add(s("i3"), s("i4"), Q.odds_bars, cancel_at=frac("i3", 0.45) - s("i3"))
    IM(s("i4"), s("i5"), "s18_coins_land", "in", tag="THE ANSWER YOU WANTED", tag_col=Q.GREEN, tag_at=1.0)
    add(s("i5"), s("i6"), Q.honest_card, at2=frac("i5", 0.4) - s("i5"))
    add(s("i6"), cards[7], Q.pattern_card)

    # ---------------- 7 · THE SCOREBOARD ----------------
    add(cards[7], s("s1"), Q.chapter_toon, n=7, title="The scoreboard", kicker="LAPTOP VS QUANTUM")
    b0 = s("s1")
    sb = dict(rows=[(s("s2") - b0, "Browsing, spreadsheets, video, games", "L", None),
                    (s("s3") - b0, "Searching a huge, unsorted list", "Q~", "1,000,000 steps vs about 1,000"),
                    (s("s4") - b0, "Simulating molecules", "Q", "new medicines and batteries"),
                    (s("s5") - b0, "Breaking certain encryption", "Q!", "in theory, with a large machine")])
    # the board, with the illustrations cut in after each row appears (the board's clock keeps running)
    segs = [(b0, frac("s2", 0.5)), (frac("s3", 0.0), frac("s3", 0.55)), (s("s4"), frac("s4", 0.5)),
            (s("s5"), frac("s5", 0.55)), (s("s6"), cards[8])]
    for a, b in segs:
        add(a, b, _resume(Q.scoreboard, a - b0), **sb)
    IM(frac("s2", 0.5), s("s3"), "s19_gamer_trophy", "in")
    IM(frac("s3", 0.55), s("s4"), "s20_filing_cabinets", "right", tag="A LITTLE FASTER, NOT MAGIC", tag_at=0.3)
    IM(frac("s4", 0.5), s("s5"), "s21_molecules_lab", "in", tag="MOLECULES", tag_col=Q.GREEN, tag_at=0.2)
    IM(frac("s5", 0.55), s("s6"), "s22_padlock_crack", "in")

    # ---------------- 8 · TODAY'S MACHINES ----------------
    add(cards[8], s("h1"), Q.chapter_toon, n=8, title="Today's machines", kicker="HOW BIG ARE THEY?")
    b0 = s("h1")
    th = dict(marks=[(s("h2") - b0 + 1.2, "YOUR LAPTOP · ~293 K", 293, Q.YEL),
                     (frac("h3", 0.72) - b0, "OUTER SPACE · ~2.7 K", 2.7, Q.SKY),
                     (frac("h3", 0.6) - b0, "THE CHIP · ~0.01 K", 0.01, Q.TEAL)])
    add(b0, frac("h3", 0.0), _resume(Q.thermo, 0), **th)
    IM(s("h3"), frac("h3", 0.55), "s23_fridge_chandelier", "in", tag="A GIANT FRIDGE", tag_at=1.4)
    add(frac("h3", 0.55), s("h4"), _resume(Q.thermo, frac("h3", 0.55) - b0), **th)
    IM(s("h4"), s("h5"), "s24_truck_rumble", "in", tag="ERRORS", tag_col=Q.RED, tag_at=1.8)
    add(s("h5"), frac("h5", 0.75), Q.logical_group, merge_at=frac("h5", 0.35) - s("h5"))
    IM(frac("h5", 0.75), s("h6"), "s25_coins_holding_hands", "in")
    add(s("h6"), s("h7"), Q.today_counts, source=SRC_TODAY)
    IM(s("h7"), frac("h7", 0.45), "s26_cobweb_supercomputer", "in")
    add(frac("h7", 0.45), cards[9], Q.headline_vs, stamp_at=s("h8") - frac("h7", 0.45) + 1.6, source=SRC_WILLOW)

    # ---------------- 9 · BITCOIN'S WALL ----------------
    add(cards[9], s("w2"), Q.chapter_toon, n=9, title="Bitcoin's wall", kicker="NOW, BITCOIN")
    IM(s("w2"), s("w3"), "s27_two_keys", "in", tag="PRIVATE KEY · PUBLIC KEY", tag_at=1.5)
    add(s("w3"), s("w4"), Q.key_street, back_at=frac("w3", 0.4) - s("w3"))
    IM(s("w4"), s("w5"), "s29_wall_coins", "in", tag="A ONE-WAY STREET", tag_at=0.4)
    IM(s("w5"), frac("w5", 0.5), "s28_one_way_street", "left")
    IM(frac("w5", 0.5), s("w6"), "s30_wrong_way_machine", "in", tag="SHOR'S ALGORITHM", tag_col=Q.RED, tag_at=0.2)
    add(s("w6"), cards[10], Q.gap_bars, today_at=s("w7") - s("w6"), shrink_at=frac("w6", 0.8) - s("w6"),
        source=SRC_EST)

    # ---------------- 10 · EXPOSED COINS ----------------
    add(cards[10], s("x1"), Q.chapter_toon, n=10, title="Exposed coins", kicker="NOT EVERY BITCOIN IS EQUAL")
    IM(s("x1"), frac("x2", 0.3), "s31_coin_envelope", "in", tag="HIDDEN UNTIL YOU SPEND", tag_at=2.0)
    add(frac("x2", 0.3), s("x3"), Q.fingerprint, at2=frac("x2", 0.75) - frac("x2", 0.3))
    IM(s("x3"), s("x4"), "s32_shop_counter", "in", tag="SPENDING SHOWS IT", tag_at=0.5)
    IM(s("x4"), s("x5"), "s33_attic_chest", "in", tag="OLD & REUSED ADDRESSES", tag_at=2.0)
    add(s("x5"), s("x6"), Q.exposed_bar, source=SRC_GLASS)
    IM(s("x6"), cards[11], "s34_searchlight_chests", "in", tag="FIRST IN LINE", tag_col=Q.RED, tag_at=1.0)

    # ---------------- 11 · THE RACE ----------------
    add(cards[11], s("r1"), Q.chapter_toon, n=11, title="The race", kicker="IS ANYONE FIXING THIS?")
    IM(s("r1"), s("r3"), "s35_crystal_padlock", "in", tag="NIST · 2024", tag_at=s("r2") - s("r1") + 1.2)
    b0 = s("r3")
    rt = dict(points=[(0.0, 0.08, "AUG 2024", "NIST standards", Q.SKY),
                      (0.6, 0.84, "2029", "Google moves over", Q.YEL),
                      (frac("r4", 0.25) - b0, 0.46, "FEB 2026", "BIP-360 · still a draft", Q.PINK),
                      (s("r5") - b0 + 1.0, 0.66, "~7 YEARS", "to move every coin", Q.RED)], source=SRC_RACE)
    add(b0, frac("r4", 0.55), _resume(Q.race_timeline, 0), **rt)
    IM(frac("r4", 0.55), s("r5"), "s36_builders_vault", "in", tag="A NEW KIND OF ADDRESS", tag_at=0.3)
    add(s("r5"), s("r6"), _resume(Q.race_timeline, s("r5") - b0), **rt)
    IM(s("r6"), cards[12], "s37_race_track", "right", tag="WHO FINISHES FIRST?", tag_at=2.5)

    # ---------------- CLOSE ----------------
    add(cards[12], s("z2"), Q.question_card)
    IM(s("z2"), s("z3"), "s38_empty_lab_small", "in", tag="TODAY: NO", tag_col=Q.GREEN, tag_at=0.4)
    add(s("z3"), s("z4"), Q.verdict, at2=0.3)
    IM(s("z4"), s("z5"), "s39_sunset_coin", "in")
    add(s("z5"), s("z6"), Q.still_spinning)
    add(s("z6"), e("z6") + 1.0, Q.ttext_card, line="This was Siphon Files.")
    add(e("z6") + 1.0, total, Q.end_toon)
    T.sort(key=lambda x: x[0])
    check(T, total)
    return T, total


def _resume(fn, off):
    """Same scene instance continued after a cut-in: its own clock keeps running."""
    def g(ctx, t, d, **p):
        return fn(ctx, t + off, d + off + 99, **p) if off else fn(ctx, t, d + 99, **p)
    g.base = fn
    g.__name__ = fn.__name__
    return g


def check(T, total):
    bad = [(round(a, 2), round(b, 2), getattr(fn, "__name__", "?")) for a, b, fn, p in T if b - a < 1.0]
    if bad:
        raise SystemExit(f"FLASH: scenes shorter than 1 s at {bad}")
    for (a1, b1, f1, _), (a2, b2, f2, _) in zip(T, T[1:]):
        if a2 < b1 - 0.05:
            raise SystemExit(f"OVERLAP: {f1.__name__} {a1:.2f}-{b1:.2f} / {f2.__name__} {a2:.2f}")
        if a2 - b1 > 0.05:
            raise SystemExit(f"GAP: {b1:.2f}-{a2:.2f} after {f1.__name__}")
    names = [p["name"] for a, b, fn, p in T if fn is Q.toon_img]
    dn = sorted({n for n in names if names.count(n) > 1})
    designs = [fn.__name__ for a, b, fn, p in T if fn is not Q.toon_img and not hasattr(fn, "base")
               and fn is not Q.chapter_toon]
    dd = sorted({d for d in designs if designs.count(d) > 1})
    if dn or dd:
        raise SystemExit(f"REPEAT: illustrations {dn} designs {dd}")
    if T[-1][1] < total - 0.05:
        raise SystemExit("timeline ends early")


def main():
    args = sys.argv[1:]
    tl = json.load(open(args[0]))
    T, total = build(tl)
    if "--still" in args:
        i = args.index("--still")
        for k in range(i + 1, len(args), 2):
            if args[k].startswith("--"):
                break
            engine.still(T, float(args[k]), args[k + 1])
            print("still", args[k], args[k + 1])
        return
    frames = None
    if "--from" in args:
        a = float(args[args.index("--from") + 1])
        b = float(args[args.index("--to") + 1])
        frames = range(int(a * engine.FPS), int(min(b, total) * engine.FPS))
    audio = None if args[1] == "none" else args[1]
    engine.render(T, total, args[2], audio=audio, frames=frames)
    print("wrote", args[2])


if __name__ == "__main__":
    main()
