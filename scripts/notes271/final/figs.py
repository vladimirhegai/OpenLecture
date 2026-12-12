"""Figure builders and a tiny simulator for the ELEC 271 final practice note (build_practice.py).

Every circuit figure is simulated in check() so a drawn answer can't disagree with the written one.
INPUT labels are read as signals: "1"/"0" are constants, "w̄3" is NOT w3, "in6 = x1" means x1.
"""
import itertools
import json

from flib import fig
from kmaptool import cells

BAR = "̄"


def imp(n, lits):
    """'1-0-' style pattern → kmaptool implicant (value, mask)."""
    v = m = 0
    for i, ch in enumerate(lits):
        b = 1 << (n - 1 - i)
        if ch == "-":
            m |= b
        elif ch == "1":
            v |= b
    return v, m


def km(title, vars_, ones, groups, dc=(), target=1):
    n = len(vars_)
    o = {"kind": "kmap", "title": title, "variables": vars_, "msb": "columns", "ones": list(ones),
         "groups": [{"cells": sorted(cells(n, imp(n, pat))), "label": lab} for pat, lab in groups]}
    if dc:
        o["dont_cares"] = list(dc)
    if target == 0:
        o["target"] = 0
    return fig(o)


def cmos(title, pdn, inputs=None, show="both"):
    o = {"kind": "cmos", "title": title, "pdn": pdn}
    if show != "both":
        o["show"] = show
    if inputs:
        o["inputs"] = inputs
    return o


def T(gate, label=None, plabel=None):
    o = {"gate": gate}
    if label:
        o["label"] = label
    if plabel:
        o["plabel"] = plabel
    return o


def S(*xs):
    return {"series": list(xs)}


def P(*xs):
    return {"parallel": list(xs)}


def logicsteps(title, steps):
    """steps: (title, figure dict, notes)."""
    lines = ["```logicsteps", f'title "{title}"']
    for t, spec, notes in steps:
        lines += [f"== {t}", json.dumps(spec, ensure_ascii=False, separators=(",", ":")), "--", notes]
    return "\n".join(lines + ["```"])


# ------------------------------------------------------------------ circuits
class Circ:
    def __init__(self, title):
        self.title, self.nodes, self.wires, self._k = title, [], [], 0

    def node(self, gate, x, y, id=None, **kw):
        if id is None:
            self._k += 1
            id = f"n{self._k}"
        self.nodes.append({"id": id, "gate": gate, "x": x, "y": y, **kw})
        return id

    def inp(self, label, x, y):
        return self.node("INPUT", x, y, label=label)

    def out(self, label, x, y, src, via=None):
        o = self.node("OUTPUT", x, y, label=label)
        self.wire(src, o + ".0", via)
        return o

    def wire(self, a, b, via=None):
        if "." not in a:
            a += ".out"
        w = {"start": a, "end": b}
        if via:
            w["via"] = via
        self.wires.append(w)

    def spec(self):
        return {"kind": "circuit", "title": self.title, "nodes": self.nodes, "wires": self.wires}

    def md(self):
        return fig(self.spec())


def data_in(c, d, x, y):
    """A data source: a label (an INPUT) or (GATE, [labels]) → a small gate fed by labelled inputs."""
    if isinstance(d, str):
        return c.inp(d, x + 120, y)
    g, ins = d[0], d[1]
    gid = c.node(g, x + 170, y, label=d[2] if len(d) > 2 else "")
    for i, lab in enumerate(ins):
        src = c.inp(lab, x, y - 25 + 50 * i / max(1, len(ins) - 1))
        c.wire(src, f"{gid}.{i}")
    return gid


def mux2(title, sel, d0, d1, out="f"):
    c = Circ(title)
    a = data_in(c, d0, 90, 90)
    b = data_in(c, d1, 90, 220)
    m = c.node("MUX", 440, 150, label="2-to-1 mux")
    c.wire(a, m + ".0", [(355, 90), (355, 130)])
    c.wire(b, m + ".1", [(365, 220), (365, 150)])
    s = c.inp(sel, 300, 300)
    c.wire(s, m + ".2", [(378, 300), (378, 170)])
    c.out(out, 570, 150, m)
    return c


def mux4_unit(c, ox, oy, data, sels, out):
    """4-to-1 mux drawn as a block: data inputs (labels) for select values 00, 01, 10, 11."""
    oy += 20
    m = c.node("BLOCK", ox + 360, oy + 150, label="4-to-1 mux", inputs=6,
               pins=["00", "01", "10", "11", sels[0], sels[1]])
    for i, d in enumerate(data):
        src = c.inp(d, ox + 90, oy + 40 + 40 * i)
        v = ox + 250 - 20 * i
        c.wire(src, f"{m}.{i}", [(v, oy + 40 + 40 * i), (v, oy + 100 + 20 * i)])
    for j, (s, v) in enumerate(zip(sels, (ox + 268, ox + 288))):
        src = c.inp(s, ox + 90, oy + 215 + 40 * j)
        c.wire(src, f"{m}.{4 + j}", [(v, oy + 215 + 40 * j), (v, oy + 180 + 20 * j)])
    c.out(out, ox + 490, oy + 150, m)
    return m


def mux4(title, data, sels, out="f"):
    c = Circ(title)
    mux4_unit(c, 0, 0, data, sels, out)
    return c


def three_mux(title, top, bot, sel, labels=("", "", ""), out="f"):
    """Two first-stage 2-to-1 muxes (top, bot = (d0, d1, select)) feeding a final mux selected by `sel`."""
    c = Circ(title)
    ms = []
    for (d0, d1, s), y, lab in zip((top, bot), (110, 300), labels):
        m = c.node("MUX", 300, y, label=lab)
        for k, (d, yy) in enumerate(((d0, y - 40), (d1, y + 5), (s, y + 50))):
            c.wire(c.inp(d, 130, yy), f"{m}.{k}")
        ms.append(m)
    f = c.node("MUX", 520, 210, label=labels[2])
    c.wire(ms[0], f + ".0", [(420, 110), (420, 190)])
    c.wire(ms[1], f + ".1", [(420, 300), (420, 210)])
    c.wire(c.inp(sel, 380, 380), f + ".2", [(450, 380), (450, 230)])
    c.out(out, 640, 210, f)
    return c


# ------------------------------------------------------------------ simulator
def signal(label, env):
    lab = label.split("=")[-1].strip()
    if lab in ("0", "1"):
        return int(lab)
    if BAR in lab:
        return 1 - env[lab.replace(BAR, "")]
    return env[lab]


def simulate(spec, env):
    nodes = {n["id"]: n for n in spec["nodes"]}
    into = {w["end"]: w["start"] for w in spec["wires"]}
    memo = {}

    def val(ref):
        nid, _, pin = ref.partition(".")
        if ref in memo:
            return memo[ref]
        n = nodes[nid]
        g = n["gate"]
        k = n.get("inputs", 2)
        if g == "INPUT":
            lab = (n.get("label") or nid).strip()
            if not lab:  # a blank stub: its name is written on the block pin it feeds
                end = next(w["end"] for w in spec["wires"] if w["start"].split(".")[0] == nid)
                blk, _, k = end.partition(".")
                lab = nodes[blk]["pins"][int(k)]
            r = signal(lab, env)
        else:
            ins = [val(into[f"{nid}.{i}"]) for i in range({"NOT": 1, "OUTPUT": 1, "MUX": 3}.get(g, k))]
            if g == "OUTPUT":
                r = ins[0]
            elif g == "MUX":
                r = ins[1] if ins[2] else ins[0]
            elif g == "BLOCK":
                lab = n.get("label", "")
                if lab.startswith("4-to-1"):
                    r = ins[2 * ins[4] + ins[5]]
                elif lab.startswith("3-to-8"):
                    r = int(ins[3] == 1 and int(pin[3:]) == 4 * ins[0] + 2 * ins[1] + ins[2])
                elif lab.startswith("FA"):
                    t = sum(ins)
                    name = n["outlabels"][int(pin[3:])]
                    r = t % 2 if name in ("S", "sum") else t // 2
                elif lab.startswith("LUT"):
                    r = int(lab.split(":")[1].strip()[2 * ins[0] + ins[1]])
                else:
                    raise ValueError(lab)
            else:
                r = {"AND": all, "NAND": all, "OR": any, "NOR": any}.get(g)
                if r:
                    r = int(r(ins))
                    if g in ("NAND", "NOR"):
                        r = 1 - r
                elif g in ("XOR", "XNOR"):
                    r = sum(ins) % 2 ^ (g == "XNOR")
                elif g == "NOT":
                    r = 1 - ins[0]
                else:
                    raise ValueError(g)
        memo[ref] = r
        return r

    return {n.get("label") or n["id"]: val(into[n["id"] + ".0"]) for n in spec["nodes"] if n["gate"] == "OUTPUT"}


def rows(names):
    for bits in itertools.product([0, 1], repeat=len(names)):
        yield dict(zip(names, bits))


def same(spec, names, f, out="f"):
    for env in rows(names):
        got = simulate(spec, env)[out]
        assert got == int(bool(f(**env))), (spec["title"], env, got)


def pdn_conducts(n, env):
    if "gate" in n:
        return env[n["gate"]] == 1
    return (all if "series" in n else any)(pdn_conducts(c, env) for c in n.get("series") or n.get("parallel"))


def cmos_f(pdn, env):
    return 0 if pdn_conducts(pdn, env) else 1


# ------------------------------------------------------------------ adder table (the user's method)
def add_table(A, B, M=0):
    """Bit | Ai | Bi* | Carry in | Total | CS, bit 0 first. Returns (markdown, sum bits, C, V, carries)."""
    n = len(A)
    a = [int(ch) for ch in reversed(A)]
    b = [int(ch) ^ M for ch in reversed(B)]
    c = M
    lines = ["| Bit | $A_i$ | $B_i^*$ | Carry in | Total | CS |", "|---|---|---|---|---|---|"]
    s, carries = [], []
    for i in range(n):
        t = a[i] + b[i] + c
        cs = f"{t // 2}{t % 2}"
        lines.append(f"| {i} | {a[i]} | {b[i]} | {c} | {t} | **{cs[0]}**{cs[1]} |")
        s.append(t % 2)
        c = t // 2
        carries.append(c)
    S = "".join(str(x) for x in reversed(s))
    C = carries[-1]
    V = int(carries[-1] != carries[-2])
    return "\n".join(lines), S, C, V, carries


def tc(bits):
    """2's complement value of a bit string."""
    v = int(bits, 2)
    return v - (1 << len(bits)) if bits[0] == "1" else v
