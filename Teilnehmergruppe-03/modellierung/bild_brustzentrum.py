"""Bild zu brustzentrum-softwarestack.md: Behandlungspfad Mammakarzinom (Phasen) x
Systemrollen (Swimlanes), unten Kontakte und Klammern. Ohne Produktnamen.
Aufruf: python3 bild_brustzentrum.py
"""

from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).parent / "brustzentrum-softwarestack.svg"

PHASEN = [
    ("Abklärung", "Bildgebung, Stanzbiopsie"),
    ("Tumorkonferenz", "prätherapeutisch"),
    ("Vorbereitung", "Aufklärung, Markierung"),
    ("Stationär", "Aufnahme bis Entlassung"),
    ("Tumorkonferenz", "postoperativ (R-Status)"),
    ("Genexpressionstest", "extern, am Präparat"),
    ("Chemotherapie", "Zyklen, ambulant"),
    ("Strahlentherapie", "Fraktionen"),
    ("Nachsorge", "Jahre, PROM-Follow-up"),
]

# Rolle, Gruppe, {Phase-Index: (Art, Text)}; Art: E = erzeugt Kontakt/Ereignis, N = nutzt/dokumentiert, X = extern
LANES = [
    ("KIS / Patientenverwaltung", "Kontaktführung", {0: ("E", "amb. Kontakte"), 2: ("E", "prästationär?"), 3: ("E", "EK + AK"),
                                                     6: ("E", "je Zyklus"), 7: ("E", "Serie"), 8: ("E", "amb. Kontakte")}),
    ("Aufrufleitsystem", "Kontaktführung", {0: ("E", "Raum + Zeit"), 2: ("E", "Raum + Zeit"), 6: ("E", "Raum + Zeit"),
                                            8: ("E", "Raum + Zeit")}),
    ("PDMS (OP, ITS)", "Kontaktführung", {2: ("N", "Prämedikation?"), 3: ("E", "OP-Aufenthalt")}),
    ("Radiologie", "Diagnostik", {0: ("N", "Mammo, Sono, MRT"), 2: ("N", "Markierung"), 8: ("N", "Kontrollen")}),
    ("Pathologie", "Diagnostik", {0: ("N", "Stanze"), 3: ("N", "Präparat, R1"), 5: ("N", "Präparat versenden")}),
    ("Labor", "Diagnostik", {2: ("N", "präop."), 3: ("N", ""), 6: ("N", "vor jedem Zyklus")}),
    ("Portal des Testherstellers", "Diagnostik", {5: ("X", "Auftrag + Befund")}),
    ("Tumorkonferenz-System", "Onkologie", {1: ("E", "Fallbesprechung"), 4: ("E", "Fallbesprechung")}),
    ("Tumordokumentation", "Onkologie", {0: ("N", "Diagnose"), 1: ("N", ""), 3: ("N", "OP, Histo"), 4: ("N", ""),
                                         6: ("N", "Therapie"), 7: ("N", "Therapie"), 8: ("N", "Verlauf → Register")}),
    ("QS-Dokumentationssoftware", "Onkologie", {0: ("N", "Biopsie zählt mit"), 3: ("N", "QS Mammachirurgie")}),
    ("Medikationssystem (AMTS)", "Therapie", {3: ("N", "stationär")}),
    ("Zytostatika-System", "Therapie", {6: ("N", "Anforderung, Gabe")}),
    ("Strahlentherapie-System", "Therapie", {7: ("N", "Plan, Fraktionen")}),
    ("PROM-Plattform", "Patient", {2: ("N", "Baseline"), 3: ("N", "nach OP, Entlassung"), 6: ("N", ""),
                                   8: ("N", "Follow-up")}),
    ("Archiv- und Viewer-System", "Querschnitt", {k: ("N", "") for k in range(9)}),
    ("ePA-Anbindung", "Querschnitt", {3: ("N", "Entlassbrief"), 8: ("N", "Befunde")}),
]

KONTAKT = ["amb. EK/AK, VK je Raum", "– (ohne Patientin)", "prästat. oder VK", "EK + AK + VK OP", "– (ohne Patientin)",
           "– (extern)", "Serie amb. EK", "Serie (Fraktionen)", "amb. EK über Jahre"]

FILL = {"E": ("#1F4E79", "#FFFFFF"), "N": ("#BDD7EE", "#1B2631"), "X": ("#FFFFFF", "#7F8C8D")}


def main():
    LW, CW, LH = 270, 148, 30
    n = len(PHASEN)
    W = LW + n * CW + 30
    top = 150
    groups = []
    for name, grp, cells in LANES:
        if not groups or groups[-1][0] != grp:
            groups.append((grp, []))
        groups[-1][1].append((name, cells))
    lanes_h = sum(22 + LH * len(g[1]) for g in groups)
    bottom = top + lanes_h
    H = bottom + 225
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
         'font-family="Helvetica, Arial, sans-serif">', f'<rect width="{W}" height="{H}" fill="#FFFFFF"/>']
    a = o.append
    a('<text x="20" y="34" font-size="21" font-weight="bold" fill="#1B2631">Brustzentrum: rund 15 Expertensysteme '
      'entlang des Behandlungspfads Mammakarzinom</text>')
    a('<text x="20" y="56" font-size="12.5" fill="#566573">Praxisbeispiel, Rollen statt Produkte · dunkel = erzeugt '
      'Kontakt/Ereignis · hell = nutzt bzw. dokumentiert am Kontakt · weiß gestrichelt = extern, ohne Kontaktbezug</text>')

    # Beispiel-3-Markierung
    x2, x4 = LW + 2 * CW, LW + 4 * CW
    a(f'<rect x="{x2}" y="70" width="{2 * CW}" height="{bottom - 70 + 120}" fill="#FEF9E7" stroke="#F1C40F" '
      'stroke-width="2" stroke-dasharray="6,4"/>')
    a(f'<text x="{x2 + CW}" y="86" font-size="12" font-weight="bold" fill="#B7950B" text-anchor="middle">'
      'Beispiel 3 (t1–t7)</text>')

    # Phasenköpfe
    for k, (t, sub) in enumerate(PHASEN):
        x = LW + k * CW
        a(f'<rect x="{x + 3}" y="96" width="{CW - 6}" height="46" rx="6" fill="#2E75B6"/>')
        a(f'<text x="{x + CW / 2}" y="115" font-size="12.5" font-weight="bold" fill="#FFFFFF" text-anchor="middle">'
          f'{escape(t)}</text>')
        a(f'<text x="{x + CW / 2}" y="132" font-size="9.5" fill="#EAF2F8" text-anchor="middle">{escape(sub)}</text>')
    a(f'<line x1="{LW}" y1="145" x2="{LW + n * CW + 18}" y2="145" stroke="#2C3E50" stroke-width="2"/>'
      f'<path d="M{LW + n * CW + 18},140 L{LW + n * CW + 28},145 L{LW + n * CW + 18},150 z" fill="#2C3E50"/>')

    y = top
    for grp, items in groups:
        a(f'<rect x="0" y="{y}" width="{W}" height="22" fill="#F2F4F4"/>'
          f'<text x="12" y="{y + 15}" font-size="11.5" font-weight="bold" fill="#566573">{escape(grp)}</text>')
        y += 22
        for name, cells in items:
            a(f'<text x="16" y="{y + 20}" font-size="12.5" fill="#1B2631">{escape(name)}</text>')
            a(f'<line x1="{LW}" y1="{y + LH / 2}" x2="{LW + n * CW}" y2="{y + LH / 2}" stroke="#E5E8E8"/>')
            for k, (kind, txt) in cells.items():
                f, tc = FILL[kind]
                x = LW + k * CW
                dash = ' stroke="#7F8C8D" stroke-dasharray="4,3"' if kind == "X" else ' stroke="#FFFFFF"'
                a(f'<rect x="{x + 4}" y="{y + 4}" width="{CW - 8}" height="{LH - 8}" rx="5" fill="{f}"{dash}/>')
                if txt:
                    a(f'<text x="{x + CW / 2}" y="{y + 19}" font-size="10" fill="{tc}" text-anchor="middle">'
                      f'{escape(txt)}</text>')
            y += LH

    # Kontakte und Klammern
    y = bottom + 14
    a(f'<text x="16" y="{y + 16}" font-size="12.5" font-weight="bold" fill="#1B2631">Kontakte (MII-Logik)</text>')
    for k, t in enumerate(KONTAKT):
        x = LW + k * CW
        a(f'<text x="{x + CW / 2}" y="{y + 16}" font-size="10.5" fill="#424949" text-anchor="middle">{escape(t)}</text>')
    y += 34
    bars = [
        (3, 4, "#AED6F1", "#2E75B6", "", "stationärer Aufenthalt = EK, Abrechnungsfall"),
        (3, 4, "#ABEBC6", "#27AE60", "", "ISiK 6: nur Abteilungskontakte"),
        (0, 9, "#FDEDEC", "#C0392B", "6,4", "Behandlungsepisode Mammakarzinom (EpisodeOfCare) – weder in ISiK noch in MII "
                                           "abgebildet; gebraucht von Tumordoku, QS, Tumorkonferenz, PROM, Portal"),
    ]
    for s, e, f, st, dash, lbl in bars:
        d = f' stroke-dasharray="{dash}"' if dash else ""
        x = LW + s * CW + 4
        w = (e - s) * CW - 8
        a(f'<rect x="{x}" y="{y}" width="{w}" height="26" rx="6" fill="{f}" stroke="{st}" stroke-width="2"{d}/>')
        if e - s == 1:
            a(f'<text x="{x + w + 14}" y="{y + 17}" font-size="11.5" fill="{st}" font-weight="bold">'
              f'{escape(lbl)}</text>')
        else:
            a(f'<text x="{x + 10}" y="{y + 17}" font-size="11.5" fill="{st}" font-weight="bold">{escape(lbl)}</text>')
        y += 34

    # Kernaussagen
    y += 10
    msgs = [
        "Der stationäre Aufenthalt ist ein Ausschnitt; die meisten Kontakte sind ambulant, in Serien oder ohne Patientin.",
        "Das Aufrufleitsystem kennt Raum und Zeit, also Versorgungsstellenkontakte. In ISiK gibt es dafür kein Ziel (A5, A11).",
        "Tumorkonferenzen und der externe Gentest haben keinen Kontaktbezug; Zytostatika laufen über viele Kontakte (A13).",
    ]
    for m in msgs:
        a(f'<text x="16" y="{y}" font-size="12" fill="#424949">• {escape(m)}</text>')
        y += 19
    a("</svg>")
    OUT.write_text("\n".join(o) + "\n")
    print(OUT.name)


if __name__ == "__main__":
    main()
