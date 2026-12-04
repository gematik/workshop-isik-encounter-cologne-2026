"""Neutrales Ablaufmodell der vier Fallbeispiele der Teilnehmergruppe 03.

Jedes Szenario ist eine Folge von Zeitpunkten (Schritten). Ein Schritt verändert den
Zustand (ein dict id -> neutraler Datensatz); nach jedem Schritt wird ein Snapshot
gezogen. Aus den Snapshots erzeugt generate.py die ISiK-6- und MII-2027-Bundles.

Die Datensätze sind bewusst standard-neutral: Kontaktebene (EK/AK/VK), Status,
Fachabteilung, Orte, Diagnosen. Erst die Renderer entscheiden, was davon im
jeweiligen Standard abbildbar ist.

Alle Codes sind Beispielcodes für die Workshop-Diskussion und fachlich zu prüfen.
"""

import copy

KH = {
    "A": {
        "name": "Klinikum Beispielstadt",
        "ik": "260500001",
        "base": "https://kis.klinikum-beispielstadt.de/fhir",
        "sid": "https://fhir.klinikum-beispielstadt.de/sid",
    },
    "B": {
        "name": "Krankenhaus Nachbarort",
        "ik": "260500002",
        "base": "https://kis.kh-nachbarort.de/fhir",
        "sid": "https://fhir.kh-nachbarort.de/sid",
    },
}

FA = {  # Fachabteilungsschlüssel nach § 301 SGB V
    "0100": "Innere Medizin",
    "0300": "Kardiologie",
    "0400": "Nephrologie",
    "2400": "Frauenheilkunde und Geburtshilfe",
    "3700": "Sonstige Fachabteilung",
    "3751": "Radiologie",  # nur im erweiterten Fachabteilungsschlüssel
}
FA_ERWEITERT = {"3751"}
OPS_5870A0 = ("Partielle (brusterhaltende) Exzision der Mamma und Destruktion von Mammagewebe: "
              "Partielle Resektion: Direkte Adaptation der benachbarten Wundflächen oder Verzicht auf Adaptation")


class Szenario:
    def __init__(self, key, titel, kurz):
        self.key = key
        self.titel = titel
        self.kurz = kurz
        self.state = {}
        self.steps = []  # (t, label, notiz, snapshot)

    def add(self, rec):
        self.state[rec["id"]] = rec
        return rec

    def get(self, rid):
        return self.state[rid]

    def snap(self, t, label, notiz=""):
        self.steps.append((t, label, notiz, copy.deepcopy(self.state)))


# --- Bausteine -------------------------------------------------------------

def patient(pid, kh, nr, family, given, gender, birth, kvnr=None, kasse=None):
    return {
        "rt": "Patient", "id": pid, "kh": kh, "nr": nr, "family": family,
        "given": given, "gender": gender, "birth": birth, "kvnr": kvnr, "kasse": kasse,
    }


def coverage(cid, kh, pat, art, payor, payor_ik=None, kvnr=None):
    return {"rt": "Coverage", "id": cid, "kh": kh, "patient": pat, "art": art,
            "payor": payor, "payor_ik": payor_ik, "kvnr": kvnr}


def account(aid, kh, nr, pat, cov, art, klasse, label):
    return {"rt": "Account", "id": aid, "kh": kh, "nr": nr, "patient": pat,
            "coverage": cov, "art": art, "klasse": klasse, "status": "active",
            "main_dx": None, "label": label}


def encounter(eid, kh, level, klasse, start, pat, label, fa=None, kontaktart=None,
              part_of=None, account=None, aufnahmenummer=None, admit=None,
              aufnahmegrund=None):
    return {
        "rt": "Encounter", "id": eid, "kh": kh, "level": level, "klasse": klasse,
        "status": "in-progress", "start": start, "end": None, "fa": fa,
        "kontaktart": kontaktart, "patient": pat, "part_of": part_of,
        "account": account, "aufnahmenummer": aufnahmenummer, "admit": admit,
        "aufnahmegrund": aufnahmegrund, "entlass": None, "locations": [],
        "dx": [], "label": label,
    }


def condition(cid, kh, pat, enc, icd, display, ver, recorded, label):
    return {"rt": "Condition", "id": cid, "kh": kh, "patient": pat, "encounter": enc,
            "icd": icd, "display": display, "ver": ver, "recorded": recorded,
            "note": None, "label": label}


def procedure(pid, kh, pat, enc, cat, start, end, label, ops=None, sct=None, display=""):
    return {"rt": "Procedure", "id": pid, "kh": kh, "patient": pat, "encounter": enc,
            "cat": cat, "start": start, "end": end, "ops": ops, "sct": sct,
            "display": display, "status": "completed", "label": label}


def loc(kind, code, display, status="active"):
    return {"kind": kind, "code": code, "display": display, "status": status}


def finish(enc, t, entlass=None):
    enc["status"] = "finished"
    enc["end"] = t
    if entlass:
        enc["entlass"] = entlass
    for l in enc["locations"]:
        if l["status"] == "active":
            l["status"] = "completed"


def T(s):
    return s + ":00+01:00"


# --- Beispiel 1 ------------------------------------------------------------

def beispiel_1():
    s = Szenario("beispiel-1", "Beispiel 1: Atemprobleme – TB-Verdacht, Isolation, Pneumonie, Herzinsuffizienz",
                 "Atemprobleme")
    s.add(patient("pat-1", "A", "P-100001", "Musterfrau", "Erika", "female", "1958-04-12",
                  "X110411319", ("AOK Rheinland/Hamburg", "104212059")))
    s.add(coverage("cov-1", "A", "pat-1", "GKV", "AOK Rheinland/Hamburg", "104212059", "X110411319"))
    s.add(account("acc-amb-1", "A", "F-2026-50001", "pat-1", "cov-1", "KV", "AMB",
                  "Abrechnungsfall ambulant"))

    t = T("2026-11-02T09:10")
    s.add(encounter("ek-1", "A", "EK", "AMB", t, "pat-1", "EK ambulant", kontaktart="ub",
                    account="acc-amb-1", aufnahmenummer="A-26-0901"))
    rad = s.add(encounter("ak-1", "A", "AK", "AMB", t, "pat-1", "AK Radiologie", fa="3751",
                          kontaktart="ub", part_of="ek-1", account="acc-amb-1",
                          aufnahmenummer="A-26-0901"))
    rad["locations"] = [loc("Station", "RAD-AMB", "Radiologische Ambulanz")]
    s.snap(t, "Termin radiologische Ambulanz", "Überweisung durch Hausarzt")

    t = T("2026-11-02T09:45")
    s.add(procedure("proc-1", "A", "pat-1", "ak-1", "363679005", T("2026-11-02T09:25"), None,
                    "Röntgen Thorax", sct="399208008", display="Röntgenaufnahme des Thorax"))
    finish(s.get("ak-1"), t)
    finish(s.get("ek-1"), t)
    s.snap(t, "Röntgen Thorax, Entlassung nach Hause", "")

    t = T("2026-11-02T17:30")
    s.add(patient("pat-2", "A", "P-100002", "Mustermann", "Hans", "male", "1955-09-30",
                  "Y210411312", ("AOK Rheinland/Hamburg", "104212059")))
    s.add(coverage("cov-2", "A", "pat-2", "GKV", "AOK Rheinland/Hamburg", "104212059", "Y210411312"))
    for p, cov, acc, ek, ak, an, cond, icd, disp in [
        ("pat-1", "cov-1", "acc-2", "ek-2", "ak-2", "A-26-1730", "cond-tb-1", "A16.2",
         "Lungentuberkulose ohne Angabe einer bakteriologischen, molekularbiologischen oder histologischen Sicherung"),
        ("pat-2", "cov-2", "acc-3", "ek-3", "ak-3", "A-26-1731", "cond-tb-2", "Z20.1",
         "Kontakt mit und Exposition gegenüber Tuberkulose"),
    ]:
        who = "Patientin" if p == "pat-1" else "Ehemann"
        s.add(account(acc, "A", "F-2026-" + an[-4:] + "0", p, cov, "DRG", "IMP",
                      f"Abrechnungsfall stationär ({who})"))
        s.add(encounter(ek, "A", "EK", "IMP", t, p, f"EK stationär ({who})", kontaktart="normalstationaer",
                        account=acc, aufnahmenummer=an, admit="E", aufnahmegrund=("01", "0", "1")))
        e = s.add(encounter(ak, "A", "AK", "IMP", t, p, f"AK Innere ({who})", fa="0100",
                            kontaktart="normalstationaer", part_of=ek, account=acc, aufnahmenummer=an))
        e["locations"] = [loc("Station", "ISO", "Isolierstation"),
                          loc("Zimmer", "ISO-01" if p == "pat-1" else "ISO-02",
                              "Isolierzimmer 1" if p == "pat-1" else "Isolierzimmer 2")]
        s.add(condition(cond, "A", p, ak, icd, disp, "provisional", t,
                        f"V. a. TB ({who})" if p == "pat-1" else "TB-Exposition (Ehemann)"))
        e["dx"] = [(cond, "referral-diagnosis", None)]
    s.snap(t, "Direktaufnahme Isolierstation (Patientin + Ehemann)", "zentrale Aufnahme umgangen")

    t = T("2026-11-04T11:00")
    s.get("cond-tb-1")["ver"] = "refuted"
    s.get("cond-tb-2")["ver"] = "refuted"
    finish(s.get("ak-3"), t, ("01", "1"))
    finish(s.get("ek-3"), t, ("01", "1"))
    s.get("acc-3")["status"] = "inactive"
    s.add(condition("cond-pneu", "A", "pat-1", "ak-2", "J18.9", "Pneumonie, nicht näher bezeichnet",
                    "confirmed", t, "Pneumonie"))
    s.get("ak-2")["dx"].append(("cond-pneu", "treatment-diagnosis", None))
    s.snap(t, "TB ausgeschlossen, Ehemann entlassen, Pneumonie", "")

    t = T("2026-11-04T14:00")
    ak2 = s.get("ak-2")
    for l in ak2["locations"]:
        l["status"] = "completed"
    ak2["locations"] += [loc("Station", "INN-3", "Innere Normalstation 3"),
                         loc("Zimmer", "INN-3-12", "Zimmer 3.12")]
    s.snap(t, "Verlegung auf internistische Normalstation", "gleiche Fachabteilung: nur Ortswechsel")

    t = T("2026-11-11T10:00")
    finish(ak2, t)
    s.add(condition("cond-hi", "A", "pat-1", "ak-2", "I50.9", "Herzinsuffizienz, nicht näher bezeichnet",
                    "confirmed", t, "Herzinsuffizienz"))
    ak2["dx"].append(("cond-hi", "treatment-diagnosis", None))
    ak4 = s.add(encounter("ak-4", "A", "AK", "IMP", t, "pat-1", "AK Kardiologie", fa="0300",
                          kontaktart="normalstationaer", part_of="ek-2", account="acc-2",
                          aufnahmenummer="A-26-1730"))
    ak4["locations"] = [loc("Station", "KAR-1", "Kardiologie Station 1"),
                        loc("Zimmer", "KAR-1-04", "Zimmer 1.04")]
    ak4["dx"] = [("cond-hi", "treatment-diagnosis", "department-main-diagnosis")]
    s.snap(t, "Herzinsuffizienz, Verlegung Kardiologie", "Fachabteilungswechsel: neuer AK")

    t = T("2026-11-18T11:00")
    ak2["dx"] = [(c, typ, "department-main-diagnosis" if c == "cond-pneu" else sub)
                 for c, typ, sub in ak2["dx"]]
    finish(ak4, t, ("01", "1"))
    finish(s.get("ek-2"), t, ("01", "1"))
    s.get("ek-2")["dx"] = [("cond-hi", "treatment-diagnosis", "DD"), ("cond-pneu", "treatment-diagnosis", "DD")]
    s.get("acc-2")["main_dx"] = "cond-hi"
    s.snap(t, "Abschluss, Entlassung, Überweisung an Kardiologen", "")
    return s


# --- Beispiel 2 ------------------------------------------------------------

def beispiel_2():
    s = Szenario("beispiel-2", "Beispiel 2: Verbringung zur nächtlichen CT-Diagnostik", "Verbringung")
    s.add(patient("pat-a", "A", "P-200001", "Beispiel", "Karl", "male", "1941-02-03",
                  "Z310411315", ("Techniker Krankenkasse", "101575519")))
    s.add(coverage("cov-a", "A", "pat-a", "GKV", "Techniker Krankenkasse", "101575519", "Z310411315"))
    s.add(account("acc-a", "A", "F-2026-61000", "pat-a", "cov-a", "DRG", "IMP", "Abrechnungsfall KH A"))

    t = T("2026-11-09T10:00")
    s.add(encounter("ek-a", "A", "EK", "IMP", t, "pat-a", "EK KH A", kontaktart="normalstationaer",
                    account="acc-a", aufnahmenummer="A-26-6100", admit="E", aufnahmegrund=("01", "0", "1")))
    ak = s.add(encounter("ak-a", "A", "AK", "IMP", t, "pat-a", "AK Nephrologie", fa="0400",
                         kontaktart="normalstationaer", part_of="ek-a", account="acc-a",
                         aufnahmenummer="A-26-6100"))
    ak["locations"] = [loc("Station", "NEP-2", "Nephrologie Station 2"),
                       loc("Zimmer", "NEP-2-07", "Zimmer 2.07"),
                       loc("Bett", "NEP-2-07-B", "Bett 2.07 B")]
    s.add(condition("cond-ckd", "A", "pat-a", "ak-a", "N18.4",
                    "Chronische Nierenkrankheit, Stadium 4", "confirmed", t, "CKD Stadium 4"))
    ak["dx"] = [("cond-ckd", "referral-diagnosis", None), ("cond-ckd", "treatment-diagnosis", None)]
    s.snap(t, "Elektive Aufnahme Nephrologie", "")

    t = T("2026-11-12T02:10")
    s.add(condition("cond-ich", "A", "pat-a", "ak-a", "S06.9", "Intrakranielle Verletzung, nicht näher bezeichnet",
                    "provisional", t, "V. a. intrakranielle Blutung"))
    ak["dx"].append(("cond-ich", "treatment-diagnosis", None))
    s.snap(t, "Nächtlicher Sturz, V. a. Hirnblutung", "CT im Haus nachts nicht besetzt")

    t = T("2026-11-12T02:40")
    ak["status"] = "onleave"
    s.get("ek-a")["status"] = "onleave"
    for l in ak["locations"]:
        l["status"] = "reserved"
    s.add(patient("pat-b", "B", "P-900077", "Beispiel", "Karl", "male", "1941-02-03",
                  "Z310411315", ("Techniker Krankenkasse", "101575519")))
    s.add(coverage("cov-b", "B", "pat-b", "SEL", KH["A"]["name"], KH["A"]["ik"]))
    s.add(account("acc-b", "B", "F-B-2026-0042", "pat-b", "cov-b", "KEK", "AMB",
                  "Abrechnungsfall KH B (Konsil für ext. KH)"))
    s.add(encounter("ek-b", "B", "EK", "AMB", t, "pat-b", "EK KH B", kontaktart="ub",
                    account="acc-b", aufnahmenummer="B-26-0042"))
    akb = s.add(encounter("ak-b", "B", "AK", "AMB", t, "pat-b", "AK Radiologie KH B", fa="3751",
                          kontaktart="ub", part_of="ek-b", account="acc-b", aufnahmenummer="B-26-0042"))
    akb["locations"] = [loc("Station", "B-CT", "CT KH B")]
    s.snap(t, "Verbringung nach KH B", "Bett in KH A freigehalten, Patient im KIS abwesend")

    t = T("2026-11-12T03:20")
    s.add(procedure("proc-ct", "B", "pat-b", "ak-b", "363679005", T("2026-11-12T02:55"), None,
                    "CT Schädel nativ", ops="3-200", display="Native Computertomographie des Schädels"))
    finish(akb, t)
    finish(s.get("ek-b"), t)
    s.snap(t, "CT Schädel in KH B, Kontakt KH B beendet", "")

    t = T("2026-11-12T03:50")
    ak["status"] = "in-progress"
    s.get("ek-a")["status"] = "in-progress"
    for l in ak["locations"]:
        l["status"] = "active"
    s.get("cond-ich")["ver"] = "refuted"
    s.snap(t, "Rückverbringung nach KH A (Annahme)", "Fallbeispiel bricht vorher ab")
    return s


# --- Beispiel 3 ------------------------------------------------------------

def beispiel_3():
    s = Szenario("beispiel-3", "Beispiel 3: Elektive Brustkrebs-OP mit Reoperation", "Brustkrebs-OP")
    s.add(patient("pat-3", "A", "P-300001", "Beispiel", "Maria", "female", "1966-07-21",
                  "M410411318", ("BARMER", "104940005")))
    s.add(coverage("cov-3", "A", "pat-3", "GKV", "BARMER", "104940005", "M410411318"))
    s.add(account("acc-3", "A", "F-2026-73000", "pat-3", "cov-3", "DRG", "IMP", "Abrechnungsfall stationär"))

    t = T("2026-11-16T07:30")
    s.add(encounter("ek-3", "A", "EK", "IMP", t, "pat-3", "EK stationär", kontaktart="normalstationaer",
                    account="acc-3", aufnahmenummer="A-26-7300", admit="E", aufnahmegrund=("01", "0", "1")))
    ak = s.add(encounter("ak-3", "A", "AK", "IMP", t, "pat-3", "AK Frauenheilkunde", fa="2400",
                         kontaktart="normalstationaer", part_of="ek-3", account="acc-3",
                         aufnahmenummer="A-26-7300"))
    ak["locations"] = [loc("Station", "GYN-1", "Gynäkologie Station 1"),
                       loc("Zimmer", "GYN-1-03", "Zimmer 1.03")]
    s.add(condition("cond-ca", "A", "pat-3", "ak-3", "C50.4",
                    "Bösartige Neubildung: Oberer äußerer Quadrant der Brustdrüse", "confirmed", t,
                    "Mammakarzinom"))
    ak["dx"] = [("cond-ca", "referral-diagnosis", None), ("cond-ca", "treatment-diagnosis", None)]
    s.snap(t, "Elektive Aufnahme Frauenheilkunde", "")

    t = T("2026-11-16T09:30")
    vk = s.add(encounter("vk-ana", "A", "VK", "IMP", T("2026-11-16T09:00"), "pat-3", "VK Anästhesie",
                         kontaktart="konsil", part_of="ak-3", account="acc-3"))
    vk["locations"] = [loc("Zimmer", "ANA-PRAEMED", "Prämedikationsraum")]
    finish(vk, t)
    s.snap(t, "Anästhesieaufklärung", "Konsil ohne Verlegung")

    t = T("2026-11-16T14:00")
    vk = s.add(encounter("vk-ir", "A", "VK", "IMP", T("2026-11-16T13:00"), "pat-3", "VK Interv. Radiologie",
                         kontaktart="ub", part_of="ak-3", account="acc-3"))
    vk["locations"] = [loc("Zimmer", "NUK-1", "Nuklearmedizin Raum 1")]
    s.add(procedure("proc-mark", "A", "pat-3", "vk-ir", "363679005", T("2026-11-16T13:10"), None,
                    "Radionuklidmarkierung", ops="3-709.0",
                    display="Szintigraphie des Lymphsystems: Planare Lymphszintigraphie zur Lokalisationsdiagnostik"))
    finish(vk, t)
    s.snap(t, "Radionuklidmarkierung des Tumors", "Untersuchung/Behandlung ohne Verlegung")

    t = T("2026-11-17T09:30")
    vk = s.add(encounter("vk-op1", "A", "VK", "IMP", T("2026-11-17T08:00"), "pat-3", "VK OP (1)",
                         kontaktart="operation", part_of="ak-3", account="acc-3"))
    vk["locations"] = [loc("Zimmer", "OP-2", "OP-Saal 2")]
    s.add(procedure("proc-op1", "A", "pat-3", "vk-op1", "387713003", T("2026-11-17T08:15"),
                    T("2026-11-17T09:20"), "Brusterhaltende OP", ops="5-870.a0",
                    display=OPS_5870A0))
    finish(vk, t)
    s.snap(t, "Operation (brusterhaltend)", "")

    t = T("2026-11-19T12:00")
    s.get("cond-ca")["note"] = "Histologie nach Erst-OP: R1 (Tumor nicht vollständig entfernt)"
    s.snap(t, "Pathologie: R1, Reoperation geplant", "kein eigener Kontakt")

    t = T("2026-11-20T09:00")
    vk = s.add(encounter("vk-op2", "A", "VK", "IMP", T("2026-11-20T08:00"), "pat-3", "VK OP (2)",
                         kontaktart="operation", part_of="ak-3", account="acc-3"))
    vk["locations"] = [loc("Zimmer", "OP-2", "OP-Saal 2")]
    s.add(procedure("proc-op2", "A", "pat-3", "vk-op2", "387713003", T("2026-11-20T08:10"),
                    T("2026-11-20T08:55"), "Reoperation (Nachresektion)", ops="5-870.a0",
                    display=OPS_5870A0))
    finish(vk, t)
    s.snap(t, "Reoperation", "selber AK")

    t = T("2026-11-23T10:00")
    ak["dx"] = [("cond-ca", "referral-diagnosis", None),
                ("cond-ca", "treatment-diagnosis", "department-main-diagnosis")]
    finish(ak, t, ("01", "1"))
    finish(s.get("ek-3"), t, ("01", "1"))
    s.get("ek-3")["dx"] = [("cond-ca", "treatment-diagnosis", "DD")]
    s.get("acc-3")["main_dx"] = "cond-ca"
    s.snap(t, "Entlassung (Annahme)", "nicht im Fallbeispiel")
    return s


# --- Beispiel 4 ------------------------------------------------------------

def beispiel_4():
    s = Szenario("beispiel-4", "Beispiel 4: Polizeiliche Zuführung in die Rechtsmedizin", "Rechtsmedizin")
    s.add(patient("pat-4", "A", "P-400001", "Unbekannt", "Unbekannt", "male", "1990",
                  None, None))
    s.add(coverage("cov-4", "A", "pat-4", "SEL", "Polizeipräsidium Beispielstadt"))
    s.add(account("acc-4", "A", "F-2026-84000", "pat-4", "cov-4", "IA", "AMB",
                  "Abrechnungsfall Gutachten (Institutsabrechnung)"))

    t = T("2026-11-21T23:40")
    s.add(encounter("ek-4", "A", "EK", "AMB", t, "pat-4", "EK ambulant", kontaktart="ub",
                    account="acc-4", aufnahmenummer="A-26-8400"))
    ak = s.add(encounter("ak-4", "A", "AK", "AMB", t, "pat-4", "AK Rechtsmedizin", fa="3700",
                         kontaktart="ub", part_of="ek-4", account="acc-4", aufnahmenummer="A-26-8400"))
    ak["locations"] = [loc("Zimmer", "RM-U1", "Rechtsmedizin Untersuchungsraum")]
    s.snap(t, "Zuführung durch die Polizei", "Identität ggf. unbekannt")

    t = T("2026-11-21T23:55")
    s.add(procedure("proc-blut", "A", "pat-4", "ak-4", "165197003", t, None, "Blutentnahme",
                    sct="82078001", display="Blutentnahme"))
    s.snap(t, "Blutentnahme für Substanz-/Drogentest", "")

    t = T("2026-11-22T00:20")
    finish(ak, t)
    finish(s.get("ek-4"), t)
    s.get("acc-4")["status"] = "inactive"
    s.snap(t, "Entlassung", "")
    return s


ALLE = [beispiel_1, beispiel_2, beispiel_3, beispiel_4]
