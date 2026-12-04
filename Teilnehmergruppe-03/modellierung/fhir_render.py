"""Renderer: neutraler Datensatz -> FHIR-Ressource nach ISiK 6.0.0 bzw. MII KDS 2027.0.0-ballot.

Ein Renderer gibt None zurück, wenn der Datensatz im jeweiligen Standard nicht als
eigene Ressource abbildbar ist (z. B. Einrichtungs- und Versorgungsstellenkontakte
in ISiK 6, Account/Coverage im MII-KDS-Basismodul).
"""

from szenarien import KH, FA, FA_ERWEITERT

V3 = "http://terminology.hl7.org/CodeSystem/v3-ActCode"
V2_0203 = "http://terminology.hl7.org/CodeSystem/v2-0203"
KDP = "http://fhir.de/CodeSystem/KontaktDiagnoseProzedur"
ROLE = "http://terminology.hl7.org/CodeSystem/diagnosis-role"
ICD = "http://fhir.de/CodeSystem/bfarm/icd-10-gm"
OPS = "http://fhir.de/CodeSystem/bfarm/ops"
SCT = "http://snomed.info/sct"
IKNR = "http://fhir.de/sid/arge-ik/iknr"
KVID = "http://fhir.de/sid/gkv/kvid-10"
PHYS = "http://terminology.hl7.org/CodeSystem/location-physical-type"
PHYS_CODE = {"Station": "wa", "Zimmer": "ro", "Bett": "bd"}
KONTAKTEBENE = {"EK": "einrichtungskontakt", "AK": "abteilungskontakt", "VK": "versorgungsstellenkontakt"}
KONTAKTEBENE_DISPLAY = {"EK": "Einrichtungskontakt", "AK": "Abteilungskontakt", "VK": "Versorgungsstellenkontakt"}
KONTAKTART = {
    "ub": "Untersuchung und Behandlung", "konsil": "Konsil", "operation": "Operation",
    "normalstationaer": "Normalstationär", "vorstationaer": "Vorstationär",
}
CAT = {"387713003": "Chirurgische Prozedur", "165197003": "Diagnostische Maßnahmen", "363679005": "Bildgebende Diagnostik"}
ROLE_DISPLAY = {"DD": "Discharge diagnosis", "AD": "Admission diagnosis"}

ISIK = "https://gematik.de/fhir/isik/StructureDefinition/"
MII = "https://www.medizininformatik-initiative.de/fhir/core/"
PROFILES = {
    "isik": {
        "Patient": ISIK + "ISiKPatient",
        "Encounter": ISIK + "ISiKKontaktGesundheitseinrichtung",
        "Condition": ISIK + "ISiKDiagnose",
        "Procedure": ISIK + "ISiKProzedur",
        "Account": ISIK + "ISiKAbrechnungsfall",
        "Coverage:GKV": ISIK + "ISiKVersicherungsverhaeltnisGesetzlich",
        "Coverage:SEL": ISIK + "ISiKVersicherungsverhaeltnisSelbstzahler",
        "Location": ISIK + "ISiKStandort",
        "Organization": ISIK + "ISiKOrganisationFachabteilung",
    },
    "mii": {
        "Patient": MII + "modul-person/StructureDefinition/Patient",
        "Encounter": MII + "modul-fall/StructureDefinition/KontaktGesundheitseinrichtung",
        "Condition": MII + "modul-diagnose/StructureDefinition/Diagnose",
        "Procedure": MII + "modul-prozedur/StructureDefinition/Procedure",
    },
}


def ref(rt, rid):
    return {"reference": f"{rt}/{rid}"}


def sid(kh, name):
    return f"{KH[kh]['sid']}/{name}"


def ext_aufnahmegrund(g):
    a, b, c = g
    base = "http://fhir.de/CodeSystem/dkgev/Aufnahmegrund"
    return {"url": "http://fhir.de/StructureDefinition/Aufnahmegrund", "extension": [
        {"url": "ErsteUndZweiteStelle", "valueCoding": {"system": base + "ErsteUndZweiteStelle", "code": a}},
        {"url": "DritteStelle", "valueCoding": {"system": base + "DritteStelle", "code": b}},
        {"url": "VierteStelle", "valueCoding": {"system": base + "VierteStelle", "code": c}},
    ]}


def discharge(e):
    a, b = e
    base = "http://fhir.de/CodeSystem/dkgev/Entlassungsgrund"
    return {"extension": [{"url": "http://fhir.de/StructureDefinition/Entlassungsgrund", "extension": [
        {"url": "ErsteUndZweiteStelle", "valueCoding": {"system": base + "ErsteUndZweiteStelle", "code": a}},
        {"url": "DritteStelle", "valueCoding": {"system": base + "DritteStelle", "code": b}},
    ]}]}


def dx_use(typ, sub):
    coding = [{"system": KDP, "code": typ}]
    if sub in ROLE_DISPLAY:
        coding.append({"system": ROLE, "code": sub, "display": ROLE_DISPLAY[sub]})
    elif sub:
        coding.append({"system": KDP, "code": sub})
    return {"coding": coding}


def service_type(fa):
    cs = "http://fhir.de/CodeSystem/dkgev/Fachabteilungsschluessel"
    if fa in FA_ERWEITERT:
        cs += "-erweitert"
    return {"coding": [{"system": cs, "code": fa, "display": FA[fa]}]}


def period(r):
    p = {"start": r["start"]}
    if r["end"]:
        p["end"] = r["end"]
    return p


# --- ISiK 6 ----------------------------------------------------------------

def isik(r, state):
    rt = r["rt"]
    kh = r["kh"]
    if rt == "Patient":
        ids = [{"use": "usual", "type": {"coding": [{"system": V2_0203, "code": "MR"}]},
                "system": sid(kh, "patientennummer"), "value": r["nr"]}]
        if r["kvnr"]:
            ids.append({"use": "official",
                        "type": {"coding": [{"system": "http://fhir.de/CodeSystem/identifier-type-de-basis",
                                             "code": "KVZ10"}]},
                        "system": KVID, "value": r["kvnr"]})
        return {"resourceType": "Patient", "identifier": ids, "active": True,
                "name": [{"use": "official", "family": r["family"], "given": [r["given"]]}],
                "gender": r["gender"], "birthDate": r["birth"]}
    if rt == "Coverage":
        c = {"resourceType": "Coverage", "status": "active",
             "type": {"coding": [{"system": "http://fhir.de/CodeSystem/versicherungsart-de-basis",
                                  "code": r["art"]}]},
             "beneficiary": ref("Patient", r["patient"]),
             "payor": [{"display": r["payor"]}]}
        if r["payor_ik"]:
            c["payor"][0]["identifier"] = {"system": IKNR, "value": r["payor_ik"]}
        if r["kvnr"]:
            c["subscriber"] = {"identifier": {"system": KVID, "value": r["kvnr"]}}
        return c
    if rt == "Account":
        a = {"resourceType": "Account",
             "identifier": [{"type": {"coding": [{"system": V2_0203, "code": "AN"}]},
                             "system": sid(kh, "abrechnungsnummer"), "value": r["nr"]}],
             "status": r["status"],
             "type": {"coding": [{"system": V3, "code": r["klasse"]}]},
             "subject": [ref("Patient", r["patient"])],
             "coverage": [{"extension": [{"url": "http://fhir.de/StructureDefinition/ExtensionAbrechnungsart",
                                          "valueCoding": {"system": "http://fhir.de/CodeSystem/dkgev/Abrechnungsart",
                                                          "code": r["art"]}}],
                           "coverage": ref("Coverage", r["coverage"])}]}
        if r["main_dx"]:
            a["extension"] = [{"url": "http://fhir.de/StructureDefinition/ExtensionAbrechnungsDiagnoseProzedur",
                               "extension": [
                                   {"url": "Use", "valueCoding": {"system": KDP, "code": "hospital-main-diagnosis"}},
                                   {"url": "Referenz", "valueReference": ref("Condition", r["main_dx"])}]}]
        return a
    if rt == "Encounter":
        if r["level"] != "AK":
            return None  # ISiK 6: Kontaktebene ist auf 'abteilungskontakt' fixiert
        e = {"resourceType": "Encounter"}
        if r["aufnahmegrund"] or (r["klasse"] == "IMP" and r["part_of"]
                                  and state[r["part_of"]].get("aufnahmegrund")):
            e["extension"] = [ext_aufnahmegrund(r["aufnahmegrund"] or state[r["part_of"]]["aufnahmegrund"])]
        e["identifier"] = [{"type": {"coding": [{"system": V2_0203, "code": "VN"}]},
                            "system": sid(kh, "aufnahmenummer"), "value": r["aufnahmenummer"]}]
        e["status"] = r["status"]
        e["class"] = {"system": V3, "code": r["klasse"]}
        e["type"] = [{"coding": [{"system": "http://fhir.de/CodeSystem/Kontaktebene",
                                  "code": "abteilungskontakt", "display": "Abteilungskontakt"}]}]
        if r["kontaktart"]:
            e["type"].append({"coding": [{"system": "http://fhir.de/CodeSystem/kontaktart-de",
                                          "code": r["kontaktart"], "display": KONTAKTART[r["kontaktart"]]}]})
        if r["fa"]:
            e["serviceType"] = service_type(r["fa"])
        e["subject"] = ref("Patient", r["patient"])
        e["period"] = period(r)
        if r["dx"]:
            e["diagnosis"] = [{"condition": ref("Condition", c), "use": dx_use(t, s)} for c, t, s in r["dx"]
                              if t in ("referral-diagnosis", "treatment-diagnosis")]
        acc = state[r["account"]]
        e["account"] = [{"reference": f"Account/{acc['id']}",
                         "identifier": {"system": sid(kh, "abrechnungsnummer"), "value": acc["nr"]}}]
        if r["klasse"] == "IMP":
            ek = state[r["part_of"]]
            h = {"admitSource": {"coding": [{"system": "http://fhir.de/CodeSystem/dgkev/Aufnahmeanlass",
                                             "code": ek["admit"]}]}}
            if r["entlass"]:
                h["dischargeDisposition"] = discharge(r["entlass"])
            e["hospitalization"] = h
        if r["locations"]:
            e["location"] = [{"location": {"reference": f"Location/loc-{l['code'].lower()}",
                                           "identifier": {"system": sid(kh, "standort"), "value": l["code"]},
                                           "display": l["display"]},
                              "status": l["status"],
                              "physicalType": {"coding": [{"system": PHYS, "code": PHYS_CODE[l["kind"]]}]}}
                             for l in r["locations"]]
        e["serviceProvider"] = {"reference": f"Organization/org-{kh.lower()}-{r['fa']}",
                                "identifier": {"system": sid(kh, "abteilung"), "value": r["fa"]},
                                "display": FA[r["fa"]]}
        return e
    if rt == "Condition":
        return condition_common(r, state, "isik")
    if rt == "Procedure":
        return procedure_common(r, state, "isik")
    raise ValueError(rt)


def isik_support(state):
    """Location- und Organization-Ressourcen, die von den ISiK-Encountern referenziert werden."""
    out = []
    seen = set()
    for r in state.values():
        if r["rt"] != "Encounter" or r["level"] != "AK":
            continue
        for l in r["locations"]:
            lid = f"loc-{l['code'].lower()}"
            if lid in seen:
                continue
            seen.add(lid)
            out.append((lid, r["kh"], {"resourceType": "Location", "id": lid,
                                       "identifier": [{"system": sid(r["kh"], "standort"), "value": l["code"]}],
                                       "status": "active", "name": l["display"], "mode": "instance",
                                       "physicalType": {"coding": [{"system": PHYS,
                                                                    "code": PHYS_CODE[l["kind"]]}]}}))
        oid = f"org-{r['kh'].lower()}-{r['fa']}"
        if oid not in seen:
            seen.add(oid)
            out.append((oid, r["kh"], {"resourceType": "Organization", "id": oid,
                                       "identifier": [{"type": {"coding": [{"system": SCT, "code": "225746001"}]},
                                                       "system": sid(r["kh"], "abteilung"), "value": r["fa"]}],
                                       "active": True, "name": FA[r["fa"]]}))
    return out


# --- MII KDS 2027.0.0-ballot -------------------------------------------------

def mii(r, state):
    rt = r["rt"]
    kh = r["kh"]
    if rt == "Patient":
        ids = [{"use": "usual", "type": {"coding": [{"system": V2_0203, "code": "MR"}]},
                "system": sid(kh, "patientennummer"), "value": r["nr"]}]
        if r["kvnr"]:
            ids.append({"use": "official",
                        "type": {"coding": [{"system": "http://fhir.de/CodeSystem/identifier-type-de-basis",
                                             "code": "KVZ10"}]},
                        "system": KVID, "value": r["kvnr"],
                        "assigner": {"identifier": {"use": "official", "system": IKNR, "value": r["kasse"][1]}}})
        return {"resourceType": "Patient", "identifier": ids,
                "name": [{"use": "official", "family": r["family"], "given": [r["given"]]}],
                "gender": r["gender"], "birthDate": r["birth"]}
    if rt in ("Coverage", "Account"):
        return None  # im MII-KDS-Basismodul kein Profil; Account nur als logische Referenz am Encounter
    if rt == "Encounter":
        e = {"resourceType": "Encounter"}
        if r["aufnahmegrund"]:
            e["extension"] = [ext_aufnahmegrund(r["aufnahmegrund"])]
        if r["level"] == "EK":
            e["identifier"] = [{"type": {"coding": [{"system": V2_0203, "code": "VN"}]},
                                "system": sid(kh, "aufnahmenummer"), "value": r["aufnahmenummer"]}]
        e["status"] = r["status"]
        e["class"] = {"system": V3, "code": r["klasse"]}
        e["type"] = [{"coding": [{"system": "http://fhir.de/CodeSystem/Kontaktebene",
                                  "code": KONTAKTEBENE[r["level"]],
                                  "display": KONTAKTEBENE_DISPLAY[r["level"]]}]}]
        if r["kontaktart"]:
            e["type"].append({"coding": [{"system": "http://fhir.de/CodeSystem/kontaktart-de",
                                          "code": r["kontaktart"], "display": KONTAKTART[r["kontaktart"]]}]})
        if r["fa"]:
            e["serviceType"] = service_type(r["fa"])
        e["subject"] = ref("Patient", r["patient"])
        e["period"] = period(r)
        if r["dx"]:
            e["diagnosis"] = [{"condition": ref("Condition", c), "use": dx_use(t, s)} for c, t, s in r["dx"]]
        if r["level"] == "EK":
            acc = state[r["account"]]
            e["account"] = [{"identifier": {"system": sid(kh, "abrechnungsnummer"), "value": acc["nr"]}}]
        if r["level"] == "EK" and r["klasse"] == "IMP":
            h = {"admitSource": {"coding": [{"system": "http://fhir.de/CodeSystem/dgkev/Aufnahmeanlass",
                                             "code": r["admit"]}]}}
            if r["entlass"]:
                h["dischargeDisposition"] = discharge(r["entlass"])
            e["hospitalization"] = h
        if r["locations"]:
            e["location"] = [{"location": {"identifier": {"system": sid(kh, "standort"), "value": l["code"]},
                                           "display": l["display"]},
                              "status": l["status"],
                              "physicalType": {"coding": [{"system": PHYS, "code": PHYS_CODE[l["kind"]]}]}}
                             for l in r["locations"]]
        e["serviceProvider"] = {"identifier": {"system": IKNR, "value": KH[kh]["ik"]}, "display": KH[kh]["name"]}
        if r["part_of"]:
            e["partOf"] = ref("Encounter", r["part_of"])
        return e
    if rt == "Condition":
        return condition_common(r, state, "mii")
    if rt == "Procedure":
        return procedure_common(r, state, "mii")
    raise ValueError(rt)


# --- gemeinsam ---------------------------------------------------------------

def condition_common(r, state, std):
    c = {"resourceType": "Condition"}
    if r["ver"] != "refuted":
        c["clinicalStatus"] = {"coding": [{"system": "http://terminology.hl7.org/CodeSystem/condition-clinical",
                                           "code": "active"}]}
    c["verificationStatus"] = {"coding": [{"system": "http://terminology.hl7.org/CodeSystem/condition-ver-status",
                                           "code": r["ver"]}]}
    c["code"] = {"coding": [{"system": ICD, "version": "2026", "code": r["icd"], "display": r["display"]}]}
    c["subject"] = ref("Patient", r["patient"])
    c["encounter"] = ref("Encounter", r["encounter"])
    c["recordedDate"] = r["recorded"]
    if r["note"]:
        c["note"] = [{"text": r["note"]}]
    return c


def procedure_common(r, state, std):
    enc = r["encounter"]
    if std == "isik" and state[enc]["level"] != "AK":
        enc = state[enc]["part_of"]  # ISiK kennt keinen VK: Prozedur hängt am Abteilungskontakt
    coding = []
    if r["ops"]:
        coding.append({"system": OPS, "version": "2026", "code": r["ops"], "display": r["display"]})
    if r["sct"]:
        coding.append({"system": SCT, "code": r["sct"], "display": r["display"]})
    p = {"resourceType": "Procedure", "status": r["status"],
         "category": {"coding": [{"system": SCT, "code": r["cat"], "display": CAT[r["cat"]]}]},
         "code": {"coding": coding},
         "subject": ref("Patient", r["patient"]),
         "encounter": ref("Encounter", enc)}
    if r["end"]:
        p["performedPeriod"] = {"start": r["start"], "end": r["end"]}
    else:
        p["performedDateTime"] = r["start"]
    return p


def render(std, r, state):
    res = (isik if std == "isik" else mii)(r, state)
    if res is None:
        return None
    key = res["resourceType"]
    if key == "Coverage":
        key = f"Coverage:{r['art']}"
    res = {"resourceType": res["resourceType"], "id": r["id"],
           "meta": {"profile": [PROFILES[std][key]]},
           **{k: v for k, v in res.items() if k != "resourceType"}}
    return res
