"""Systemlandkarte zu anwendungsfaelle.md: KIS (ISiK-6-Server) in der Mitte, die
konsumierenden Systeme drumherum, je mit Abdeckung, Zugriffsart, KHZG-FTB und
betroffenen Anforderungen. Aufruf: python3 bild_anwendungsfaelle.py
"""

from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).parent / "anwendungsfaelle.svg"

COV = {  # Abdeckung: Füllung, Rahmen, Wort
    "ok": ("#EAFAF1", "#27AE60", "geht"),
    "umweg": ("#FEF5E7", "#E67E22", "Umweg"),
    "fehlt": ("#FDEDEC", "#C0392B", "fehlt"),
    "extern": ("#F2F3F4", "#95A5A6", "außerhalb ISiK"),
}

# (Name, UC, Zugriff, braucht, Abdeckung, FTB, Anforderungen)
KLINISCH = [
    ("PDMS Anästhesie / OP", "UC02", "GET", "aktiver Kontakt, OP als eigener Kontakt", "umweg", "3", "A5"),
    ("CDS Hygiene / Infektionsschutz", "UC03", "SUB+GET", "Verdacht / ausgeräumt, Ort", "umweg", "4", "A2 A7"),
    ("CDS AMTS / Nierendosierung", "UC04", "GET", "aktiver Kontakt + Diagnosen", "ok", "4 5", ""),
    ("Medikation / eMAR (Closed Loop)", "UC05", "SUB", "Verordnung über Verlegung, Abwesenheit", "umweg", "5", "A12 A13–A16"),
    ("Leistungsanforderung (RIS, Patho)", "–", "–", "Auftrag → durchführender Kontakt → Befund", "fehlt", "6", "A5 A17"),
    ("LIS Labor / Toxikologie", "UC10", "GET", "Auftragszuordnung, Sichtbarkeit", "umweg", "6", "A8"),
    ("Tumordokumentation", "UC08", "GET", "OP ↔ Aufenthalt, Reoperation", "ok", "3", "A5"),
    ("Entlassmanagement / eArztbrief", "UC07", "GET", "alle Kontakte des Aufenthalts", "umweg", "2 3", "A1"),
]
ADMIN = [
    ("Bettenmanagement / Stationsboard", "UC01", "SUB+GET", "wer liegt jetzt wo, wer ist abwesend", "umweg", "8", "A3 A11"),
    ("Küche / Speisenversorgung", "–", "SUB", "Zimmer, Verlegung, nüchtern vor OP", "umweg", "–", "A2 A3 A6"),
    ("Reinigung / Bettenaufbereitung", "–", "SUB", "Bett frei, Schlussdesinfektion", "ok", "8 11", ""),
    ("Patiententransport", "–", "SUB", "Wege zu Untersuchungen ohne Verlegung", "umweg", "–", "A5"),
    ("PpUGV · PPR 2.0 · Dienstplanung", "–", "GET", "Station je Schicht mit Zeitraum", "umweg", "3", "A11 A12"),
    ("Medizincontrolling / Grouper", "UC09", "GET", "Verweildauer je Fachabteilung, HD", "ok", "–", ""),
    ("Pforte / Patientenauskunft", "–", "GET", "aktuelle Station, Auskunftssperre", "umweg", "10", "A8"),
]
PATIENT = [
    ("Patientenportal", "UC13", "SUB+GET", "geplanter Kontakt, Entlassung, Freigabe", "umweg", "2", "A6 A18 A19"),
    ("PROM-Plattform", "UC06", "SUB", "Aufnahme vs. Verlegung vs. Entlassung", "umweg", "2", "A2 A4 A6"),
]
EXTERN = [
    ("KH B (Verbringung)", "UC12", "–", "Kontakt + Befund im Partnerhaus", "fehlt", "7 9", "A10"),
    ("Niedergelassene / ePA", "–", "KIM/ePA", "Entlassbrief, Medikationsplan", "extern", "2", ""),
    ("DIZ / MII-Kerndatensatz", "–", "ETL", "EK/AK/VK mit partOf (vollständig)", "extern", "–", ""),
]

W, H = 1560, 1180
BW, BH = 450, 66


def box(o, x, y, item, w=BW):
    name, uc, zugriff, braucht, cov, ftb, req = item
    f, s, word = COV[cov]
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{BH}" rx="8" fill="{f}" stroke="{s}" stroke-width="2"/>')
    o.append(f'<text x="{x + 12}" y="{y + 22}" font-size="14" font-weight="bold" fill="#1B2631">{escape(name)}</text>')
    o.append(f'<text x="{x + 12}" y="{y + 42}" font-size="11.5" fill="#424949">{escape(braucht)}</text>')
    meta = " · ".join(p for p in (uc if uc != "–" else "", zugriff if zugriff != "–" else "") if p)
    o.append(f'<text x="{x + 12}" y="{y + 59}" font-size="10.5" fill="#7F8C8D">{escape(meta)}</text>')
    o.append(f'<text x="{x + w - 10}" y="{y + 22}" font-size="11" font-weight="bold" fill="{s}" '
             f'text-anchor="end">{escape(word)}</text>')
    bx = x + w - 10
    if req:
        o.append(f'<text x="{bx}" y="{y + 59}" font-size="10.5" font-weight="bold" fill="#C0392B" '
                 f'text-anchor="end">{escape(req)}</text>')
    if ftb != "–":
        strong = any(n in ("2", "3", "4", "5", "6") for n in ftb.split())
        label = "FTB " + ftb
        tw = 8 + 6.4 * len(label)
        fx = x + w - 10 - tw
        if strong:
            o.append(f'<rect x="{fx}" y="{y + 30}" width="{tw}" height="16" rx="8" fill="#1F4E79"/>'
                     f'<text x="{fx + tw / 2}" y="{y + 42}" font-size="10" font-weight="bold" fill="#FFFFFF" '
                     f'text-anchor="middle">{label}</text>')
        else:
            o.append(f'<rect x="{fx}" y="{y + 30}" width="{tw}" height="16" rx="8" fill="#FFFFFF" '
                     f'stroke="#1F4E79"/><text x="{fx + tw / 2}" y="{y + 42}" font-size="10" fill="#1F4E79" '
                     f'text-anchor="middle">{label}</text>')
    return item


def line(o, x1, y1, x2, y2, zugriff):
    if zugriff in ("–",):
        dash, col, wdt = ' stroke-dasharray="2,5"', "#C0392B", 1.6
    elif zugriff in ("KIM/ePA", "ETL"):
        dash, col, wdt = ' stroke-dasharray="2,5"', "#95A5A6", 1.6
    elif zugriff == "SUB":
        dash, col, wdt = ' stroke-dasharray="7,5"', "#5D6D7E", 1.6
    elif zugriff == "GET":
        dash, col, wdt = "", "#5D6D7E", 1.6
    else:
        dash, col, wdt = "", "#5D6D7E", 3
    o.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{wdt}"{dash}/>')


def main():
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
         'font-family="Helvetica, Arial, sans-serif">', f'<rect width="{W}" height="{H}" fill="#FFFFFF"/>']
    o.append('<text x="24" y="38" font-size="22" font-weight="bold" fill="#1B2631">'
             'Wer braucht die Kontaktstruktur? – Systeme im Krankenhaus und ISiK 6</text>')
    o.append('<text x="24" y="62" font-size="13" fill="#566573">Teilnehmergruppe 03 · aus den vier Fallbeispielen '
             'abgeleitet · Abdeckung = was ISiK 6.0.0 heute liefert · rot = Anforderungen A1–A19 '
             '(anwendungsfaelle.md)</text>')

    cx, cy, cw, ch = 575, 340, 410, 470  # KIS-Kasten
    lx, rx = 40, W - 40 - BW
    top_y = 110
    col_y0 = 270

    # Linien zuerst (unter den Kästen)
    for k, it in enumerate(KLINISCH):
        y = col_y0 + k * 76 + BH / 2
        line(o, lx + BW, y, cx, cy + 40 + k * (ch - 80) / (len(KLINISCH) - 1), it[2])
    for k, it in enumerate(ADMIN):
        y = col_y0 + k * 76 + BH / 2
        line(o, rx, y, cx + cw, cy + 40 + k * (ch - 80) / (len(ADMIN) - 1), it[2])
    px = [W / 2 - BW - 20, W / 2 + 20]
    for k, it in enumerate(PATIENT):
        line(o, px[k] + BW / 2, top_y + BH, cx + cw / 2 + (k - 0.5) * 160, cy, it[2])
    ey = 960
    ex = [40 + k * (BW + 35) + 10 for k in range(3)]
    for k, it in enumerate(EXTERN):
        line(o, ex[k] + BW / 2, ey, cx + cw / 2 + (k - 1) * 150, cy + ch, it[2])

    # Gruppenüberschriften
    for x, y, t in [(lx, col_y0 - 14, "Klinische Systeme"), (rx, col_y0 - 14, "Administration und Logistik"),
                    (px[0], top_y - 12, "Patient")]:
        o.append(f'<text x="{x}" y="{y}" font-size="15" font-weight="bold" fill="#2E75B6">{t}</text>')

    # KIS
    o.append(f'<rect x="{cx}" y="{cy}" width="{cw}" height="{ch}" rx="12" fill="#EBF5FB" stroke="#2E75B6" '
             'stroke-width="3"/>')
    lines = [
        ("KIS / Patientenverwaltung", 18, "bold", "#1B2631"),
        ("ISiK-6-Server", 14, "bold", "#2E75B6"),
        ("", 6, "", ""),
        ("Encounter – nur Abteilungskontakt", 13, "", "#1B2631"),
        ("  kein Einrichtungs-/Versorgungsstellenkontakt", 12, "", "#C0392B"),
        ("Account (Fallnummer) · Condition · Procedure", 13, "", "#1B2631"),
        ("Location mit Bettstatus · Medikation", 13, "", "#1B2631"),
        ("  kein ServiceRequest-Profil", 12, "", "#C0392B"),
        ("", 6, "", ""),
        ("Suche (GET)", 13, "bold", "#1B2631"),
        ("  patient, status, class, type, account, date", 12, "", "#424949"),
        ("  nicht: location, service-type, part-of", 12, "", "#C0392B"),
        ("  Ort ohne Zeitraum, Abwesenheit ohne Zeitraum", 12, "", "#C0392B"),
        ("", 6, "", ""),
        ("Subscription (SUB)", 13, "bold", "#1B2631"),
        ("  Topic „Encounter geändert“, id-only", 12, "", "#424949"),
        ("  keine Ereignisse Aufnahme / Verlegung /", 12, "", "#C0392B"),
        ("  Abwesenheit / Entlassung, keine Historie", 12, "", "#C0392B"),
        ("  patient-merge vorhanden", 12, "", "#27AE60"),
    ]
    y = cy + 34
    for t, fs, fw, col in lines:
        if t:
            o.append(f'<text x="{cx + 20}" y="{y}" font-size="{fs}" font-weight="{fw or "normal"}" '
                     f'fill="{col}">{escape(t)}</text>')
        y += fs + 9 if t else fs

    for k, it in enumerate(KLINISCH):
        box(o, lx, col_y0 + k * 76, it)
    for k, it in enumerate(ADMIN):
        box(o, rx, col_y0 + k * 76, it)
    for k, it in enumerate(PATIENT):
        box(o, px[k], top_y, it)

    # Hausgrenze
    o.append(f'<line x1="20" y1="{ey - 40}" x2="{W - 20}" y2="{ey - 40}" stroke="#95A5A6" stroke-width="2" '
             'stroke-dasharray="12,6"/>')
    o.append(f'<text x="24" y="{ey - 48}" font-size="12" font-style="italic" fill="#7F8C8D">'
             'Hausgrenze – ISiK endet hier</text>')
    o.append(f'<text x="24" y="{ey - 14}" font-size="15" font-weight="bold" fill="#2E75B6">Außerhalb des Hauses</text>')
    for k, it in enumerate(EXTERN):
        box(o, ex[k], ey, it)

    # Legende
    ly = H - 110
    o.append(f'<text x="24" y="{ly}" font-size="13" font-weight="bold" fill="#566573">Legende</text>')
    xx = 24
    for cov in ("ok", "umweg", "fehlt", "extern"):
        f, s, word = COV[cov]
        o.append(f'<rect x="{xx}" y="{ly + 12}" width="28" height="16" rx="4" fill="{f}" stroke="{s}" stroke-width="2"/>'
                 f'<text x="{xx + 36}" y="{ly + 25}" font-size="12" fill="#424949">{escape(word)}</text>')
        xx += 160
    for dash, wdt, lbl in [("", 1.6, "GET (Suche)"), ("7,5", 1.6, "SUB (Subscription)"), ("", 3, "GET + SUB"),
                           ("2,5", 1.6, "kein Weg")]:
        d = f' stroke-dasharray="{dash}"' if dash else ""
        o.append(f'<line x1="{xx}" y1="{ly + 20}" x2="{xx + 40}" y2="{ly + 20}" stroke="#5D6D7E" '
                 f'stroke-width="{wdt}"{d}/><text x="{xx + 48}" y="{ly + 25}" font-size="12" fill="#424949">'
                 f'{lbl}</text>')
        xx += 175
    o.append(f'<rect x="24" y="{ly + 42}" width="52" height="16" rx="8" fill="#1F4E79"/>'
             f'<text x="50" y="{ly + 54}" font-size="10" font-weight="bold" fill="#FFFFFF" text-anchor="middle">FTB n</text>'
             f'<text x="86" y="{ly + 55}" font-size="12" fill="#424949">KHZG-Fördertatbestand 2–6: '
             'Abschlag bis 2 % nach § 5 Abs. 3h KHEntgG, wenn nicht bereitgestellt</text>')
    o.append(f'<rect x="760" y="{ly + 42}" width="52" height="16" rx="8" fill="#FFFFFF" stroke="#1F4E79"/>'
             f'<text x="786" y="{ly + 54}" font-size="10" fill="#1F4E79" text-anchor="middle">FTB n</text>'
             f'<text x="822" y="{ly + 55}" font-size="12" fill="#424949">übrige Fördertatbestände</text>')
    o.append(f'<text x="24" y="{ly + 84}" font-size="11" fill="#7F8C8D">UCxx = Anwendungsfall in anwendungsfaelle.md · '
             'Requests und Notifications der UCs liegen validiert in austausch/</text>')
    o.append("</svg>")
    OUT.write_text("\n".join(o) + "\n")
    print(OUT.name)


if __name__ == "__main__":
    main()
