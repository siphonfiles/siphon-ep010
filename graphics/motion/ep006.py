"""Episode 006 (the AI-cryptography scare and Bitcoin under $42,000, 2-5 Dec 2026) visuals, cut to the sound
timeline from sound/ep006/ep006_mix.py. No Thomas on screen (owner, 5 Dec 2026): code graphics + captured X posts.

Usage:
  python3 ep006.py <timeline.json> <audio|none> <out.mp4> [--still T out.png ...] [--from S --to E]
No card design is used twice (owner rule, 24 Nov 2026): see check_unique().
"""
import json
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import engine  # noqa: E402
import scenes as S  # noqa: E402
import scenes_ep005 as E  # noqa: E402
import scenes_ep006 as X  # noqa: E402


ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
_IMG = os.path.join(ROOT, "illustrations", "ep006", "img")
S.ILL_DIR = _IMG
S.END_NOTE = "Sources in the description"
OUTSIDE = {"a14_blank_headstones", "c1_government_building", "c6_balcony_phone", "e1_rain_street", "g1_dawn_city",
           "g8_padlock_rain", "a12_island_penthouse"}
# light sources per image (x, y in the 1920x1080 frame of the still, radius, mode): every light flickers (owner rule)
LIGHTS = {
    "a3_abandoned_office_tokyo": (1040, 90, 260, "flicker"), "a9_empty_subway": (900, 60, 400, "flicker"),
    "b2_turnstile": (1082, 338, 300, "slow"), "b3_quantum_chandelier": (920, 400, 320, "slow"),
    "b4_server_aisle": (741, 108, 260, "flicker"), "d1_red_wall": (960, 30, 300, "flicker"),
    "d7_old_miner_pc": (740, 690, 80, "slow"), "e1_rain_street": (400, 72, 220, "flicker"),
    "e4_tagged_box": (720, 60, 300, "flicker"), "e6_walking_away": (640, 80, 200, "flicker"),
    "f1_locksmith_bench": (880, 280, 260, "flicker"), "g6_empty_podium": (1120, 520, 220, "slow"),
    "t4_coat_hook_empty": (600, 220, 200, "flicker"), "t5_sealed_envelope": (1140, 140, 260, "flicker"),
    "f2_new_lock": (700, 420, 220, "slow"),
}
RIPPLE = {"t1_falling_monitor", "d1_red_wall"}


REJECTED = {"a12_island_penthouse", "c6_balcony_phone", "d13_round_table"}   # see illustrations/ep006/README.md


def _have(name):
    if name in REJECTED:
        return False
    return all(os.path.exists(os.path.join(_IMG, f)) for f in (f"{name}.jpg", f"{name}_depth.png"))


def il_params(name, move="in", **p):
    q = dict(name=name, move=move, warm=False)
    if name in OUTSIDE:
        q["motes"] = False
    if name in LIGHTS:
        x, y, r, mode = LIGHTS[name]
        q["flick"] = dict(lights=[dict(x=x, y=y, r=r, thr=0.55, amb=0.5)], mode=mode,
                          depth=0.3 if mode == "flicker" else 0.45, seed=sum(map(ord, name)) % 97)
    if name in RIPPLE:
        q["ripple"] = dict(thr=70, guard=16, amp=4.0, wl=520.0, speed=1.0, drift=0.0)
    q.update(p)
    return q


def _off(fn, off):
    def g(ctx, t, d, **p):
        return fn(ctx, t + off, d + off, **p)
    g.base = getattr(fn, "base", fn)
    g.__name__ = getattr(fn, "__name__", "scene")
    return g


def punch(T, inserts):
    """Lay illustration inserts over the timeline: the scene underneath pauses visually and resumes where it
    would have been (its own clock keeps running); slivers under 1 s become the illustration's tail/head."""
    out = []
    for a, b, fn, p in T:
        pieces = [(a, b)]
        for ia, ib, *_ in inserts:
            nxt = []
            for pa, pb in pieces:
                if ib <= pa or ia >= pb:
                    nxt.append((pa, pb))
                    continue
                if pa < ia:
                    nxt.append((pa, ia))
                if ib < pb:
                    nxt.append((ib, pb))
            pieces = nxt
        for pa, pb in pieces:
            if pb - pa < 1.0 and (pa, pb) != (a, b):
                continue
            out.append((pa, pb, fn if pa == a else _off(fn, pa - a), p))
    for ia, ib, name, p in inserts:
        if p.pop("_clip", False):
            out.append((ia, ib, X.clip3d, p))
        else:
            out.append((ia, ib, S.illus, p))
    out.sort(key=lambda x: x[0])
    # close any gap a dropped sliver left by stretching the neighbour before it
    fixed = []
    for i, (a, b, fn, p) in enumerate(out):
        if i + 1 < len(out) and out[i + 1][0] - b > 0.02 and out[i + 1][0] - b < 1.0:
            b = out[i + 1][0]
        fixed.append((a, b, fn, p))
    return fixed


def blank(ctx, t, d, **p):
    """Nothing but the theme backdrop."""


def nxt_after(lst, after):
    return min(x for x in lst if x >= after - 0.05)


def build(tl):
    ev = tl["events"]
    v = {e["id"]: (e["t"], e["t"] + e["dur"]) for e in ev if e["kind"] == "voice"}
    hits = [e["t"] for e in ev if e["kind"] == "hit"]
    cards = [e["t"] for e in ev if e["kind"] == "card"]
    total = tl["total"]
    T = []

    def add(a, b, fn, **p):
        if b - a > 0.02:
            T.append((a, b, fn, p))

    s = lambda k: v[k][0]
    e = lambda k: v[k][1]
    frac = lambda k, f: v[k][0] + f * (v[k][1] - v[k][0])
    rel = lambda k, base: s(k) - base
    card = lambda after: nxt_after(cards, after)

    def post(a, b, img, **p):
        add(a, b, X.x_post, img=img, **p)

    INS = []

    def IL(a, b, name, move="in", fallback=None, **p):
        """A full illustration scene (replaces a card)."""
        if _have(name):
            T.append((a, b, S.illus, il_params(name, move, **p)))
        else:
            add(a, b, S.statement, line=fallback or p.get("statement") or p.get("line") or " ", color=S.GREY)

    def CL(a, b, name, fallback=None, **p):
        """A Blender clip (blender/frames/<name>/)."""
        if X.have_clip(name):
            T.append((a, b, X.clip3d, dict(name=name, **p)))
        else:
            add(a, b, S.statement, line=fallback or p.get("statement") or p.get("line") or " ", color=S.GREY)

    def ins(a, b, name, move="in", **p):
        """An illustration laid over part of a longer scene."""
        if _have(name) and b - a >= 1.5:
            INS.append((a, b, name, il_params(name, move, **p)))

    # ---------------- TEASER ----------------
    IL(0.0, s("t2"), "t1_falling_monitor", "in", fi=0.6, kicker="FRIDAY 4 DECEMBER 2026",
       line="Bitcoin falls 13% in about 35 minutes.", source="[S1]")
    c = card(e("t2"))
    add(s("t2"), c, E.statement_v, v=0, line="Its lowest price in almost three years.")
    add(c, s("t3"), E.big_number_v, v=0, value=41666, prefix="$", suffix="", caption="FRIDAY NIGHT · 4 DECEMBER 2026",
        count_for=0.9, source="[S1]")
    CL(s("t3"), s("t4"), "padlock_turn", statement="Nobody hacked it. No key was stolen.")
    IL(s("t4"), s("t5"), "t4_coat_hook_empty", "left", statement="Some of the people who built it had already sold.")
    IL(s("t5"), s("t6"), "t5_sealed_envelope", "in", statement="AI had found something. Nobody would say what.")
    add(s("t6"), s("t7"), S.statement, line="Every time before, it came back.", color=S.GREY)
    add(s("t7"), s("t8"), S.statement, line="So this week, people asked a different question.")
    h = nxt_after(hits, e("t8"))
    add(s("t8"), h, E.statement_v, v=3, line="Is this time the same?")
    c = card(h)
    add(h, c, S.black)
    add(c, s("i3"), S.title_card, title="THE LOCK")

    # ---------------- INTRO (no self-introduction, no on-screen note: owner, 5 Dec 2026) ----------------
    c = card(e("i3"))
    add(s("i3"), c, E.explainer_v, v=0, name="AS OF 5 DECEMBER 2026",
        lines=[(0.4, "Every claim is sourced."), (1.2, "Sources in the description.")])

    # ---------------- ACT 1: EVERY TIME ----------------
    add(c, s("a1"), E.chapter_v, v=0, title="Every time", kicker="CHAPTER 1 · THIRTEEN YEARS OF CRASHES")
    b0 = s("a1")
    steps = [
        (0.3, 0, "DECEMBER 2013 · ABOUT $1,150", "5 DEC · CHINA'S CENTRAL BANK STEPS IN", False),
        (rel("a2", b0) + 1.5, 1, "ABOUT HALF, IN WEEKS", "DECEMBER 2013", True),
        (rel("a3", b0), 2, "FEBRUARY 2014 · MT. GOX", "WITHDRAWALS STOP · THEN COLLAPSE", False),
        (rel("a4", b0), 3, "JANUARY 2015 · UNDER $200", "ABOUT −85%", True),
        (rel("a5", b0), 4, "2017 · A NEW HIGH", "", False),
        (rel("a6", b0), 6, "SEPTEMBER 2017 · CHINA", "TOKEN SALES BANNED · ABOUT −40%", True),
        (rel("a7", b0), 7, "DECEMBER 2017 · NEARLY $20,000", "", False),
        (rel("a8", b0), 8, "DECEMBER 2018 · −84%", "", True),
        (rel("a9", b0), 10, "MARCH 2020 · A PANDEMIC", "ABOUT HALF IN A DAY", True),
        (rel("a10", b0), 11, "END OF 2020 · ABOVE $20,000", "", False),
        (rel("a11", b0), 13, "MAY 2021 · CHINA BANS MINING", "BITCOIN HALVES", True),
        (rel("a12", b0), 15, "NOVEMBER 2022 · FTX", "ABOUT $15,500 · −77%", True),
        (rel("a13", b0), 16, "MARCH 2024 · A NEW RECORD", "16 MONTHS LATER", False),
    ]
    add(b0, s("a14"), X.btc_history, steps=steps, source="[S1–S5]")
    add(s("a14"), s("a15"), X.death_counter, source="[S6]")
    IL(s("a15"), s("a16"), "a14_blank_headstones", "in", kicker="THE MOST FREQUENT NAME ON THE LIST",
       line="Peter Schiff, the gold investor.", source="[S6]")
    post(s("a16"), s("a17"), "07_schiff_hodlers_denial_2128980441336025160.png", kicker="PETER SCHIFF · ON X · THIS WEEK",
         source="[S7]")
    add(s("a17"), s("a18"), S.statement, line="So what is different this time? Not the size of the fall.")
    add(s("a18"), s("a19"), X.drawdowns, title="PEAK TO BOTTOM · APPROXIMATE", source="[S1]",
        rows=[("2014–15", 85, "MT. GOX", False), ("2018", 84, "", False), ("2022", 77, "FTX", False),
              ("NOW", 67, "FROM ≈ $126K", True)])
    add(s("a19"), s("a20"), E.statement_v, v=0, line="What is different is the target.", color=S.AMBER)
    c = card(e("a20"))
    add(s("a20"), c, E.explainer_v, v=3, name="WHAT EACH CRASH HIT",
        lines=[(0.3, "An exchange"), (0.9, "A government"), (1.5, "A fraud"),
               (frac("a20", 0.62) - s("a20"), "This time: the maths that guards every coin")])

    # ---------------- ACT 2: THE ONE-WAY DOOR ----------------
    add(c, s("b1"), E.chapter_v, v=1, title="The one-way door", kicker="CHAPTER 2 · THE MATHS")
    add(s("b1"), s("b3"), X.one_way_door, back_at=rel("b2", s("b1")) + 2.4)
    add(s("b3"), s("b4"), E.explainer_v, v=1, name="THE OLD THREAT",
        lines=[(0.3, "Quantum computers"), (frac("b3", 0.55) - s("b3"), "Not yet built at the size needed")])
    h = nxt_after(hits, e("b4"))
    IL(s("b4"), s("b5"), "b4_server_aisle", "in", kicker="AUTUMN 2026", line="A second name: AI.")
    add(s("b5"), s("b6"), E.explainer_v, v=4, name="NOVEMBER 2026", source="[S8]",
        lines=[(0.3, "Anthropic · OpenAI"), (1.2, "Each: a claimed proof"), (2.2, "A problem open since the 1970s")])
    add(s("b6"), s("b7"), E.quote_v, v=1, quote="…virtually certain… sitting on bombshells.",
        who="SCOTT AARONSON · BLOG · 25 NOVEMBER 2026", source="[S8]")
    add(s("b7"), s("b8"), E.quote_v, v=2, quote="Will Bitcoin inevitably go to zero?",
        who="CHAMATH PALIHAPITIYA · ESSAY · 27 NOVEMBER 2026 · THE QUESTION, IN SUBSTANCE", source="[S9]")
    c = card(e("b8"))
    add(s("b8"), c, S.statement, line="Adam Back. Cited in the Bitcoin white paper.", color=S.GREY)
    post(c, s("b9"), "12_adamback_sky_not_falling_2127006507699195963.png", kicker="ADAM BACK · ON X",
         source="[S10]", mark=(0.3, 0.62))
    add(s("b9"), s("b10"), E.explainer_v, v=5, name="ANTHROPIC · 30 NOVEMBER", source="[S11]",
        lines=[(0.3, "Four papers"), (1.4, "A theoretical attack"),
               (frac("b9", 0.5) - s("b9"), "On the maths behind the new post-quantum standards")])
    add(s("b10"), s("b11"), E.quote_v, v=3,
        quote="…do not have practical, real-world consequences for today's security systems.",
        who="ANTHROPIC · 30 NOVEMBER 2026", source="[S11]")
    add(s("b11"), s("c1"), S.statement, line="Almost nobody quoted that sentence.")

    # fix: chapter 3 card sits between b11 and c1 (move the statement end to the card)
    T.pop()
    c = card(e("b11"))
    add(s("b11"), c, S.statement, line="Almost nobody quoted that sentence.")

    # ---------------- ACT 3: THE WARNING ----------------
    add(c, s("c1"), E.chapter_v, v=2, title="The warning", kicker="CHAPTER 3 · 2 DECEMBER 2026")
    add(s("c1"), s("c2"), E.explainer_v, v=2, name="JOINT STATEMENT", source="[S12]",
        lines=[(0.3, "NSA"), (0.8, "CISA"), (1.3, "White House cyber office")])
    add(s("c2"), s("c3"), E.quote_v, v=4,
        quote="…discoveries that impact the security of some cryptography currently in use.",
        who="NSA · CISA · ONCD · 2 DECEMBER 2026", source="[S12]")
    c = card(e("c3"))
    add(s("c3"), c, S.statement, line="It names no algorithm.")
    add(c, s("c4"), E.quote_v, v=5, quote="…do not present an immediate and widespread threat.",
        who="NSA · CISA · ONCD · 2 DECEMBER 2026", source="[S12]")
    add(s("c4"), s("c5"), E.countdown_v, v=0, label="NOW", sub="NSA · NATIONAL SECURITY SYSTEMS · MOVE TO POST-QUANTUM")
    post(s("c5"), s("c6"), "14_cloudflare_joint_statement_2128331729010115041.png", kicker="CLOUDFLARE · ON X",
         source="[S13]")
    IL(s("c6"), s("c7"), "c6_balcony_phone", "in", kicker="2 DECEMBER · CALIFORNIA, THAT EVENING",
       line="Cloudflare's CEO, Matthew Prince, starts answering questions on X.", source="[S14]")
    post(s("c7"), s("c8"), "03_zarv_deleted_tweet_2128395243078979921.png", side="left",
         caption="“There are things worse than that.” Later deleted.", source="[S14]")
    post(s("c8"), s("c9"), "01_prince_briefed_2128329678633287903.png", kicker="MATTHEW PRINCE · ON X", source="[S14]")
    post(s("c9"), s("c10"), "02_prince_assume_rsa_ecc_2128333858798186982.png", side="right",
         caption="RSA. Or elliptic curves.", source="[S14]")
    h = nxt_after(hits, e("c10"))
    c = card(h)
    add(s("c10"), c, S.statement, line="Bitcoin signs every transaction with elliptic curves.", color=S.RED)

    # ---------------- ACT 4: THE SELL-OFF ----------------
    add(c, s("d1"), E.chapter_v, v=3, title="The sell-off", kicker="CHAPTER 4 · 3 DECEMBER 2026")
    add(s("d1"), s("d2"), E.big_number_v, v=1, value=14, prefix="−", suffix="%", caption="THURSDAY · TO ABOUT $50,800",
        count_for=1.0, source="[S1]")
    post(s("d2"), s("d3"), "08_bitpaine_sold_half_2128356400552374419.png", kicker="BIT PAINE · ON X", source="[S15]")
    add(s("d3"), s("d5"), S.code_names, title="WHO IS REPLYING", source="[S22]",
        rows=[("BIP-360", "CO-AUTHOR: HUNTER BEAST"), ("ITS JOB", "PROTECT BITCOIN FROM QUANTUM ATTACKS")])
    post(s("d5"), s("d6"), "09_hunterbeast_sold_2128358312773357768.png", kicker="HUNTER BEAST · ON X", source="[S15]")
    post(s("d6"), s("d7"), "10_hunterbeast_why_sold_2129029246412861460.png", kicker="TWO DAYS LATER", source="[S15]")
    IL(s("d7"), s("d8"), "d7_old_miner_pc", "in", kicker="ON THE BLOCKCHAIN",
       line="Coins from Bitcoin's earliest days start to move.")
    post(s("d8"), s("d9"), "11_hunterbeast_p2pk_moving_2128698925788070169.png", side="left",
         caption="“Why now?”", source="[S15]")
    post(s("d9"), s("d10"), "04_musk_safe_for_now_2128373091260633307.png", kicker="ELON MUSK · ON X", source="[S16]")
    post(s("d10"), s("d11"), "05_saylor_no_practical_attack_2128496979781058717.png", kicker="MICHAEL SAYLOR · ON X",
         source="[S16]")
    post(s("d11"), s("d12"), "06_schiff_digital_gold_2128470566286033167.png", kicker="PETER SCHIFF · ON X",
         source="[S7]")
    add(s("d12"), s("d13"), S.dossier, stamp="DID NOT BREAK\nRSA-2048", source="[S17]",
        lines=[(0.3, "FINANCIAL TIMES · 3 DEC"), (1.2, "Source: OpenAI, Anthropic"),
               (frac("d12", 0.6) - s("d12"), "Two people familiar")])
    c = card(e("d13"))
    add(s("d13"), c, S.checklist, title="NINE BITCOIN DEVELOPERS · 3 DECEMBER", source="[S18]",
        items=[(0.3, "A joint statement"), (frac("d13", 0.45) - s("d13"), "Post-quantum signatures: top priority")])

    # ---------------- ACT 5: FRIDAY ----------------
    add(c, s("e1"), E.chapter_scan, v=0, title="Friday", kicker="CHAPTER 5 · 4 DECEMBER 2026")
    IL(s("e1"), s("e2"), "e1_rain_street", "in", kicker="FRIDAY 4 DECEMBER", line="Bitcoin breaks below $50,000.",
       source="[S1]")
    c = card(e("e2"))
    add(s("e2"), c, X.price_drop, start=47900, low=41666, minutes=35, source="[S1]")
    add(c, s("e3"), E.big_number_v, v=2, value=41666, prefix="$", suffix="", caption="−13% · ABOUT 35 MINUTES",
        count_for=0.8, source="[S1]")
    add(s("e3"), s("e4"), S.big_number, value=4, prefix="≈ $", suffix=" BILLION",
        caption="leveraged bets liquidated in a day", count_for=1.0, source="[S19]")
    add(s("e4"), s("e4b"), E.address_card, addr="50 BTC", label="ARKHAM LABEL · “SATOSHI NAKAMOTO”",
        note="SATURDAY 5 DECEMBER · MOVED", source="[S20]")
    add(s("e4b"), s("e5"), X.price_floor, label="< $41,000",
        sub="SATURDAY 5 DECEMBER · LOWEST SINCE JANUARY 2024", source="[S25]")
    post(s("e5"), s("e6"), "13_cointelegraph_arkham_fake_labels_2129169247372812734.png", kicker="COINTELEGRAPH · ON X",
         source="[S20]")
    c = card(e("e6")) if any(x > e("e6") for x in cards) else e("e6") + 1.2
    IL(s("e6"), c, "e6_walking_away", "in", kicker="SATURDAY · WILLY WOO, ANALYST",
       line="Sold 80% of his bitcoin.", source="[S21]", fallback="Willy Woo: sold 80% of his bitcoin.")

    # ---------------- ACT 6: THE FIX ----------------
    add(c, s("f1"), E.chapter_scan, v=1, title="The fix", kicker="CHAPTER 6 · WHAT BITCOIN IS DOING")
    add(s("f1"), s("f2"), S.question, q="So what is Bitcoin doing about it?")
    add(s("f2"), s("f3"), E.status_board, title="BIP-360 · AS OF 5 DECEMBER 2026", source="[S22]",
        rows=[("WHAT", "A new output type"), ("PUBLIC KEY", "Hidden until spent"), ("ADDED", "February 2026"),
              ("STATUS", "Draft")])
    add(s("f3"), s("f4"), S.timeline, title="NINE DEVELOPERS · DRAFTS BY END OF JANUARY 2027", source="[S18]",
        points=[("1", "A post-quantum signature"), ("2", "A way to use it in scripts"), ("3", "A new output type")])
    add(s("f4"), s("f5"), S.explainer, name="Hash-based", source="[S18]",
        lines=[(0.4, "signatures"), (frac("f4", 0.5) - s("f4"), "the same family of maths as Bitcoin mining")])
    add(s("f5"), s("f6"), X.sig_bytes, source="[S24]")
    h = nxt_after(hits, e("f6"))
    add(s("f6"), s("f7"), S.statement, line="No upgrade can move a coin. Its owner has to.")
    if X.have_clip("coin_wall"):
        CL(s("f7"), s("f8"), "coin_wall", kicker="ALL 21 MILLION BITCOIN · EACH CUBE = 100,000",
           line="6.5–7 million with the public key already on-chain. Red: attributed to Satoshi.", source="[S23]")
    else:
        add(s("f7"), s("f8"), X.exposed_coins, sat_at=frac("f7", 0.7) - s("f7"), source="[S23]")
    IL(s("f8"), s("f9"), "f7_glass_cases", "left", statement="Nobody knows how many will ever be moved.")
    c = card(e("f9"))
    add(s("f9"), c, E.post_card, v=0, when="3 DEC 2026", who="NINE BITCOIN DEVELOPERS · DELVING BITCOIN",
        lines=[(0.3, "Adoption “will depend on Bitcoin's users"), (1.4, "like any other proposal.”")], source="[S18]")

    # ---------------- FINALE ----------------
    add(c, s("g1"), E.chapter_v, v=4, title="Is this time the same?", kicker="AS OF 5 DECEMBER 2026")
    IL(s("g1"), s("g2"), "g1_dawn_city", "up", statement="So, is this time the same?")
    add(s("g2"), s("g6"), X.record_board, title="ON THE RECORD · AS OF 5 DECEMBER 2026", source="[S12][S18][S22]",
        rows=[(rel("g3", s("g2")), "A BITCOIN KEY RECOVERED · AI OR QUANTUM", "Not shown", S.INK),
              (rel("g4", s("g2")), "THE US GOVERNMENT · THE THREAT", "Not immediate", S.INK),
              (frac("g4", 0.6) - s("g2"), "THE US GOVERNMENT · WHAT WAS FOUND", "Not said", S.RED),
              (rel("g5", s("g2")), "BITCOIN · THE FIX", "On paper, not on the network", S.AMBER)])
    add(s("g6"), s("g7"), S.dominoes, labels=["EXCHANGES", "GOVERNMENTS", "FOUNDERS"])
    add(s("g7"), s("g8"), E.statement_v, v=0, line="This one is about trust in mathematics.", color=S.AMBER)
    if X.have_clip("padlock_rain"):
        CL(s("g8"), s("g9"), "padlock_rain", fo=0.0, statement="Below $41,000. And no lock had been opened.")
        CL(s("g9"), s("g10"), "padlock_rain", start=s("g9") - s("g8"), fi=0.0,
           statement="If that changes, we'll update the description below.")
    else:
        IL(s("g8"), s("g9"), "g8_padlock_rain", "in", statement="Below $41,000. And no lock had been opened.")
        add(s("g9"), s("g10"), S.statement, line="If that changes, we'll update the description below.")
    add(s("g10"), e("g10") + .6, S.statement, line="This is Siphon Files.", color=S.GREY)
    add(e("g10") + .6, total, S.end_card)

    ins(s("a1"), frac("a1", 0.6), "a1_bank_grille", kicker="5 DECEMBER 2013 · CHINA'S CENTRAL BANK",
        line="Banks told to stay away from Bitcoin.", source="[S2]")
    ins(s("a3"), e("a3"), "a3_abandoned_office_tokyo", "left", kicker="FEBRUARY 2014 · MT. GOX",
        line="Withdrawals stop. Then it collapses.", source="[S3]")
    ins(s("a9"), frac("a9", 0.55), "a9_empty_subway", kicker="MARCH 2020", line="A pandemic.")
    ins(s("a12"), frac("a12", 0.5), "a12_island_penthouse", kicker="NOVEMBER 2022 · FTX", line="It collapses.",
        source="[S5]")
    ins(s("b1"), frac("b1", 0.5), "b1_key_and_padlock", "in")
    if X.have_clip("curve_door"):
        INS.append((frac("b2", 0.5), s("b3"), "curve_door", dict(_clip=True, name="curve_door", start=1.6,
                                                                kicker="BITCOIN'S CURVE · y² = x³ + 7",
                                                                line="Easy one way. No known way back.")))
    ins(s("b3"), frac("b3", 0.55), "b3_quantum_chandelier", "up", kicker="QUANTUM COMPUTERS",
        line="Not yet built at the size needed.")
    ins(s("b6"), frac("b6", 0.4), "b6_chalk_board", "in", kicker="25 NOVEMBER · SCOTT AARONSON", source="[S8]")
    ins(s("c1"), frac("c1", 0.5), "c1_government_building", "up", kicker="2 DECEMBER 2026 · WASHINGTON", source="[S12]")
    ins(frac("d1", 0.5), e("d1"), "d1_red_wall", "in", kicker="THURSDAY 3 DECEMBER", line="−14%. About $50,800.",
        source="[S1]")
    ins(s("d12"), frac("d12", 0.38), "d12_printing_press", "in", kicker="3 DECEMBER · FINANCIAL TIMES", source="[S17]")
    ins(s("d13"), frac("d13", 0.5), "d13_round_table", "in", kicker="THAT EVENING · NINE BITCOIN DEVELOPERS",
        source="[S18]")
    ins(s("e4"), frac("e4", 0.45), "e4_tagged_box", "in", kicker="SATURDAY MORNING · ONE MORE ALERT", source="[S20]")
    ins(s("f2"), frac("f2", 0.35), "f2_new_lock", "in", kicker="BIP-360 · HUNTER BEAST'S PROPOSAL", source="[S22]")
    ins(s("f4"), frac("f4", 0.5), "f1_locksmith_bench", "left", kicker="HASH-BASED SIGNATURES", source="[S18]")
    ins(frac("f5", 0.72), e("f5") + 0.3, "f5_paper_stack", "in", statement="Thousands of bytes.")
    ins(s("g6"), frac("g6", 0.5), "g6_empty_podium", "in", statement="Every crash before this one was about trust in people.")
    T[:] = punch(T, INS)
    T.sort(key=lambda x: x[0])
    check_unique(T)
    check_no_flash(T)
    return T, total


def check_unique(T):
    seen, T0 = set(), []
    for a, b, fn, p in T:
        if id(p) not in seen:
            seen.add(id(p))
            T0.append((a, b, getattr(fn, "base", fn), p))
    designs = [(fn.__name__, p.get("v")) for a, b, fn, p in T0 if True
               and fn not in (S.statement, S.black, E.statement_v, X.x_post, blank, S.illus, X.clip3d)]
    names = [p["name"] for a, b, fn, p in T0 if fn is S.illus]
    dn = sorted({n for n in names if names.count(n) > 1})
    dd = sorted({d for d in designs if designs.count(d) > 1}, key=str)
    imgs = [p["img"] for a, b, fn, p in T0 if fn is X.x_post]
    di = sorted({i for i in imgs if imgs.count(i) > 1})
    if dd or di or dn:
        raise SystemExit(f"REPEAT: designs {dd} posts {di} illustrations {dn}")


def check_no_flash(T):
    bad = [(round(a, 2), round(b, 2), fn.__name__) for a, b, fn, p in T
           if b - a < 1.0 and fn is not S.black and fn is not blank]
    if bad:
        raise SystemExit(f"FLASH: scenes shorter than 1 s at {bad} - fix the cut before rendering")
    T2 = sorted(T, key=lambda x: x[0])
    for (a1, b1, f1, _), (a2, b2, f2, _) in zip(T2, T2[1:]):
        if a2 < b1 - 0.05:
            raise SystemExit(f"OVERLAP: {f1.__name__} {a1:.2f}-{b1:.2f} and {f2.__name__} {a2:.2f}")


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
