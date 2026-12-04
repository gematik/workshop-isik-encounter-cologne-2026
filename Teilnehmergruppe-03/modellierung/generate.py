"""Erzeugt aus szenarien.py pro Zeitpunkt ein Snapshot-Bundle (type=collection) für
ISiK 6.0.0 und MII KDS 2027.0.0-ballot sowie je Szenario und Standard eine
Lifecycle-Grafik (SVG) im Stil der CodeX-Radiation-Therapy-Overview.

Aufruf: python3 generate.py   (schreibt nach bundles/ und lifecycle/)
"""

import json
import re
import shutil
from pathlib import Path
from xml.sax.saxutils import escape

import fhir_render as fr
from szenarien import ALLE, KH

HERE = Path(__file__).parent
STD = {
    "isik": ("ISiK 6.0.0", "isik6"),
    "mii": ("MII KDS 2027.0.0-ballot", "mii2027"),
}


def slug(s):
    s = s.lower().replace("ä", "ae").replace("ö", "oe").replace("ü", "ue").replace("ß", "ss")
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")[:40]


def build(sz, std):
    """Rendert alle Snapshots; vergibt versionId/lastUpdated; ermittelt Änderungen."""
    prev = {}  # id -> (body_json, version, lastUpdated)
    steps = []
    for i, (t, label, notiz, state) in enumerate(sz.steps):
        entries = []
        changes = {}  # id -> ("neu"|"geändert"|"gleich", [felder])
        for rid, rec in state.items():
            res = fr.render(std, rec, state)
            if res is None:
                continue
            entries.append((rec["kh"], res))
        if std == "isik":
            for sid_, kh, res in fr.isik_support(state):
                key = res["resourceType"]
                res = {"resourceType": key, "id": sid_, "meta": {"profile": [fr.PROFILES["isik"][key]]},
                       **{k: v for k, v in res.items() if k not in ("resourceType", "id")}}
                entries.append((kh, res))
        out = []
        for kh, res in entries:
            rid = res["id"]
            body = {k: v for k, v in res.items() if k != "meta"}
            bj = json.dumps(body, sort_keys=True)
            if rid not in prev:
                ver, lu, kind, fields = 1, t, "neu", []
            elif prev[rid][0] != bj:
                old = json.loads(prev[rid][0])
                fields = sorted(k for k in set(old) | set(body) if old.get(k) != body.get(k))
                ver, lu, kind = prev[rid][1] + 1, t, "geändert"
            else:
                ver, lu, kind, fields = prev[rid][1], prev[rid][2], "gleich", []
            prev[rid] = (bj, ver, lu)
            res["meta"] = {"versionId": str(ver), "lastUpdated": lu, **res["meta"]}
            changes[rid] = (kind, fields, ver)
            out.append((kh, res))
        steps.append({"i": i, "t": t, "label": label, "notiz": notiz, "entries": out,
                      "changes": changes, "state": state})
    return steps


def write_bundles(sz, std, steps):
    d = HERE / "bundles" / STD[std][1] / sz.key
    d.mkdir(parents=True, exist_ok=True)
    files = []
    for s in steps:
        b = {"resourceType": "Bundle", "id": f"{sz.key}-{std}-t{s['i'] + 1:02d}",
             "meta": {"lastUpdated": s["t"]}, "type": "collection", "timestamp": s["t"],
             "entry": [{"fullUrl": f"{KH[kh]['base']}/{r['resourceType']}/{r['id']}", "resource": r}
                       for kh, r in s["entries"]]}
        f = d / f"t{s['i'] + 1:02d}-{slug(s['label'])}.json"
        f.write_text(json.dumps(b, ensure_ascii=False, indent=2) + "\n")
        files.append(f)
    return files


# --- Lanes -------------------------------------------------------------------

def lanes(sz, std, steps):
    """Reihenfolge und Beschriftung der Swimlanes (auch nicht abbildbare Datensätze)."""
    final = steps[-1]["state"]
    order = []
    encs = [r for r in final.values() if r["rt"] == "Encounter"]

    def kids(pid):
        return [r for r in encs if r["part_of"] == pid]

    for kh in sorted({r["kh"] for r in encs}):
        for ek in [r for r in encs if r["level"] == "EK" and r["kh"] == kh]:
            order.append(("Kontakte (Encounter)", ek, 0))
            for ak in kids(ek["id"]):
                order.append(("Kontakte (Encounter)", ak, 1))
                for vk in kids(ak["id"]):
                    order.append(("Kontakte (Encounter)", vk, 2))
    for rt, grp in [("Condition", "Diagnosen (Condition)"), ("Procedure", "Prozeduren (Procedure)"),
                    ("Account", "Abrechnung (Account, Coverage)"), ("Coverage", "Abrechnung (Account, Coverage)"),
                    ("Patient", "Patient")]:
        for r in final.values():
            if r["rt"] == rt:
                order.append((grp, r, 0))
    return order


def lane_title(rec):
    rt = rec["rt"]
    if rt == "Encounter":
        return f"{rec['level']} · {rec['label'].split(' ', 1)[1] if ' ' in rec['label'] else rec['label']}"
    if rt == "Patient":
        return f"{rec['given']} {rec['family']} (KH {rec['kh']})"
    if rt == "Coverage":
        return f"{rec['art']} · {rec['payor']}"
    return rec.get("label", rec["id"])


def seg_state(rec):
    rt = rec["rt"]
    if rt == "Encounter":
        return rec["status"]
    if rt == "Condition":
        return rec["ver"]
    if rt == "Account":
        return rec["status"]
    return rec.get("status", "")


COL = {
    ("Encounter", "EK"): ("#AED6F1", "#EBF5FB"),
    ("Encounter", "AK"): ("#ABEBC6", "#EAFAF1"),
    ("Encounter", "VK"): ("#F5CBA7", "#FDF2E9"),
}


def fill(rec, st):
    rt = rec["rt"]
    if rt == "Encounter":
        act, fin = COL[("Encounter", rec["level"])]
        return {"in-progress": act, "finished": fin, "onleave": "#F9E79F"}.get(st, act)
    if rt == "Condition":
        return {"provisional": "#E8DAEF", "confirmed": "#C39BD3", "refuted": "#F2F3F4"}[st]
    if rt == "Procedure":
        return "#FAD7A0"
    if rt == "Account":
        return {"active": "#D5D8DC", "inactive": "#F2F3F4"}[st]
    return "#E5E8E8"


def wrap(text, n):
    words, lines, cur = text.split(), [], ""
    for w in words:
        if len(cur) + len(w) + 1 > n and cur:
            lines.append(cur)
            cur = w
        else:
            cur = (cur + " " + w).strip()
    if cur:
        lines.append(cur)
    return lines


def svg(sz, std, steps):
    n = len(steps)
    LW, CW, LH, GH = 300, 168, 44, 26
    top = 205
    order = lanes(sz, std, steps)
    groups = []
    for g, rec, lvl in order:
        if not groups or groups[-1][0] != g:
            groups.append((g, []))
        groups[-1][1].append((rec, lvl))
    height = top + sum(GH + LH * len(l) for _, l in groups) + 120
    width = LW + n * CW + 40
    o = []
    a = o.append
    a(f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
      f'viewBox="0 0 {width} {height}" font-family="Helvetica, Arial, sans-serif">')
    a(f'<rect width="{width}" height="{height}" fill="#FFFFFF"/>')
    a('<defs><marker id="arr" markerWidth="10" markerHeight="10" refX="9" refY="5" orient="auto">'
      '<path d="M0,0 L10,5 L0,10 z" fill="#2C3E50"/></marker>'
      '<pattern id="hatch" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
      '<line x1="0" y1="0" x2="0" y2="8" stroke="#D5D8DC" stroke-width="3"/></pattern></defs>')
    a(f'<text x="16" y="30" font-size="18" font-weight="bold" fill="#1B2631">{escape(sz.titel)}</text>')
    a(f'<text x="16" y="52" font-size="14" fill="#2E75B6" font-weight="bold">{STD[std][0]}</text>'
      f'<text x="{16 + 9 * len(STD[std][0])}" y="52" font-size="12" fill="#566573"> – '
      'Ressourcen-Lifecycle; Spalte = Snapshot-Bundle zum Zeitpunkt; vN = meta.versionId; '
      'rot = in diesem Schritt geändert (geänderte Elemente darunter)</text>')
    # Zeitachse
    ay = 182
    a(f'<line x1="{LW - 20}" y1="{ay}" x2="{LW + n * CW + 25}" y2="{ay}" stroke="#2C3E50" '
      f'stroke-width="2" marker-end="url(#arr)"/>')
    for s in steps:
        x = LW + s["i"] * CW
        for k, line in enumerate(wrap(s["label"], 26)[:4]):
            a(f'<text x="{x + 4}" y="{82 + 14 * k}" font-size="11.5" font-weight="bold" '
              f'fill="#1B2631">{escape(line)}</text>')
        for k, line in enumerate(wrap(s["notiz"], 32)[:2]):
            a(f'<text x="{x + 4}" y="{140 + 12 * k}" font-size="10" font-style="italic" fill="#7F8C8D">'
              f'{escape(line)}</text>')
        d, tm = s["t"][:10], s["t"][11:16]
        a(f'<text x="{x + 4}" y="{170}" font-size="11" fill="#2E75B6">'
          f't{s["i"] + 1} · {d[8:10]}.{d[5:7]}. {tm}</text>')
        a(f'<circle cx="{x}" cy="{ay}" r="4" fill="#2C3E50"/>')
        a(f'<line x1="{x}" y1="{ay}" x2="{x}" y2="{height - 110}" stroke="#2C3E50" '
          f'stroke-width="1" stroke-dasharray="6,5" opacity="0.5"/>')
    y = top
    for g, items in groups:
        a(f'<rect x="0" y="{y}" width="{width}" height="{GH}" fill="#F2F4F4"/>')
        a(f'<text x="12" y="{y + 17}" font-size="12" font-weight="bold" fill="#566573">{escape(g)}</text>')
        y += GH
        for rec, lvl in items:
            rid = rec["id"]
            ind = 14 * lvl
            rendered = any(rid in s["changes"] for s in steps)
            prof = rec["rt"]
            if rendered:
                last = [s for s in steps if rid in s["changes"]][-1]
                r_ = dict((r["id"], r) for _, r in last["entries"])[rid]
                prof = r_["meta"]["profile"][0].rsplit("/", 1)[1]
            a(f'<rect x="{8 + ind}" y="{y + 5}" width="{LW - 30 - ind}" height="{LH - 10}" rx="4" '
              f'fill="#FFFFFF" stroke="#98A4AE" stroke-width="1.5"/>')
            a(f'<text x="{16 + ind}" y="{y + 18}" font-size="9.5" fill="#7F8C8D">'
              f'{escape(prof)} · {escape(rid)}</text>')
            a(f'<text x="{16 + ind}" y="{y + 32}" font-size="12" font-weight="bold" fill="#1B2631">'
              f'{escape(lane_title(rec))}</text>')
            first = True
            for s in steps:
                if rid not in s["state"]:
                    continue
                x = LW + s["i"] * CW
                srec = s["state"][rid]
                if rid not in s["changes"]:
                    a(f'<rect x="{x + 1}" y="{y + 5}" width="{CW - 2}" height="{LH - 10}" '
                      f'fill="url(#hatch)" stroke="#ABB2B9" stroke-dasharray="4,3"/>')
                    if first:
                        why = "nicht abbildbar" if rec["rt"] == "Encounter" else "kein Profil"
                        a(f'<text x="{x + 6}" y="{y + 26}" font-size="10.5" fill="#7F8C8D" '
                          f'font-style="italic">{why}</text>')
                    first = False
                    continue
                kind, fields, ver = s["changes"][rid]
                st = seg_state(srec)
                stroke = ' stroke="#B7950B" stroke-dasharray="5,3"' if st == "onleave" else ' stroke="#FFFFFF"'
                a(f'<rect x="{x + 1}" y="{y + 5}" width="{CW - 2}" height="{LH - 10}" '
                  f'fill="{fill(srec, st)}"{stroke}/>')
                red = kind != "gleich"
                col = "#C0392B" if red else "#424949"
                txt = f"v{ver}" + (f" · {st}" if st else "")
                if kind == "neu":
                    txt += " · neu"
                deco = ' text-decoration="line-through"' if st == "refuted" else ""
                bold = ' font-weight="bold"' if red else ""
                a(f'<text x="{x + 6}" y="{y + 20}" font-size="10.5" fill="{col}"'
                  f'{bold}{deco}>{escape(txt)}</text>')
                if fields:
                    f_ = ", ".join(fields)
                    if len(f_) > 30:
                        f_ = f_[:29] + "…"
                    a(f'<text x="{x + 6}" y="{y + 33}" font-size="9" fill="#C0392B">{escape(f_)}</text>')
                first = False
            y += LH
    # Legende
    y = height - 95
    a(f'<text x="16" y="{y}" font-size="12" font-weight="bold" fill="#566573">Legende</text>')
    items = [("#AED6F1", "Einrichtungskontakt (EK)"), ("#ABEBC6", "Abteilungskontakt (AK)"),
             ("#F5CBA7", "Versorgungsstellenkontakt (VK)"), ("#F9E79F", "Kontakt onleave"),
             ("#E8DAEF", "Diagnose provisional"), ("#C39BD3", "Diagnose confirmed"),
             ("#F2F3F4", "refuted / inactive"), ("#FAD7A0", "Prozedur"), ("#D5D8DC", "Account active"),
             ("url(#hatch)", "im Standard nicht abbildbar")]
    for k, (c, lbl) in enumerate(items):
        cx = 16 + (k % 5) * 235
        cy = y + 14 + (k // 5) * 24
        a(f'<rect x="{cx}" y="{cy}" width="26" height="14" fill="{c}" stroke="#98A4AE"/>')
        a(f'<text x="{cx + 34}" y="{cy + 11}" font-size="11" fill="#424949">{escape(lbl)}</text>')
    a(f'<text x="16" y="{height - 22}" font-size="10" fill="#7F8C8D">Helle Farbtöne = Kontakt finished. '
      'Spalten sind gleich breit, nicht zeitproportional. Codes sind Beispielcodes.</text>')
    a("</svg>")
    d = HERE / "lifecycle"
    d.mkdir(exist_ok=True)
    f = d / f"{sz.key}-{STD[std][1]}.svg"
    f.write_text("\n".join(o) + "\n")
    return f


def step_table(steps):
    rows = ["| t | Zeitpunkt | Ereignis | neu | geändert (Elemente) |", "|---|---|---|---|---|"]
    for s in steps:
        neu = [rid for rid, (k, _, _) in s["changes"].items() if k == "neu"]
        ch = [f"{rid} v{v} ({', '.join(f)})" for rid, (k, f, v) in s["changes"].items() if k == "geändert"]
        d = s["t"]
        rows.append(f"| t{s['i'] + 1} | {d[8:10]}.{d[5:7]}. {d[11:16]} | {s['label']} | "
                    f"{', '.join(neu) or '–'} | {'<br>'.join(ch) or '–'} |")
    return "\n".join(rows)


def main():
    for sub in ("bundles", "lifecycle"):
        shutil.rmtree(HERE / sub, ignore_errors=True)
    tables = {}
    for mk in ALLE:
        sz = mk()
        for std in STD:
            steps = build(sz, std)
            write_bundles(sz, std, steps)
            svg(sz, std, steps)
            tables[(sz.key, std)] = (sz.titel, step_table(steps))
    md = ["<!-- generiert von generate.py -->"]
    for (key, std), (titel, tab) in tables.items():
        md += [f"### {titel} – {STD[std][0]}", "", tab, ""]
    (HERE / "schritte.md").write_text("\n".join(md))
    print("ok")


if __name__ == "__main__":
    main()
