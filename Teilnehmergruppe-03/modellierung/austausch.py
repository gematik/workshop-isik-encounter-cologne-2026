"""Konkrete Austauschbeispiele (ISiK 6) aus den Snapshots: pro Anwendungsfall
- Such-Requests mit dem Suchergebnis-Bundle (searchset), das ein ISiK-Server zum
  Zeitpunkt t liefern würde, bzw.
- eine ISiKSubscription und die id-only-Notifications, die sie über die Zeit auslöst,
  samt der Bedeutung, die der Konsument selbst herausrechnen muss.

Aufruf: python3 austausch.py   (nach generate.py; schreibt nach austausch/)
"""

import json
import shutil
from pathlib import Path

import generate as g
from szenarien import ALLE, KH

HERE = Path(__file__).parent
OUT = HERE / "austausch"
ISIK_TOPIC = "https://gematik.de/fhir/isik/SubscriptionTopic/Resource/"
UNSUPPORTED = {"Encounter": {"location", "service-type", "part-of", "subject"},
               "Condition": {"verification-status", "code"}}


def snapshots():
    out = {}
    for mk in ALLE:
        sz = mk()
        out[sz.key] = (sz, g.build(sz, "isik"))
    return out


# --- Suche ---------------------------------------------------------------------

def ref_of(v):
    return v.get("reference") if isinstance(v, dict) else None


def match(res, param, value):
    rt = res["resourceType"]
    vals = value.split(",")
    if param == "_id":
        return res["id"] in vals
    if param in ("patient", "subject"):
        r = res.get("subject")
        r = r[0] if isinstance(r, list) else r
        return ref_of(r) in vals
    if param == "status":
        return res.get("status") in vals
    if param == "class":
        return res.get("class", {}).get("code") in vals
    if param == "encounter":
        return ref_of(res.get("encounter")) in vals
    if param == "account:identifier":
        return any(f"{a['identifier']['system']}|{a['identifier']['value']}" in vals for a in res.get("account", []))
    if param == "date-start":
        return res.get("period", {}).get("start", "") >= value[2:]
    if param == "clinical-status":
        return any(c["code"] in vals for c in res.get("clinicalStatus", {}).get("coding", []))
    raise ValueError(f"{rt}?{param}")


def search(step, kh, query):
    path, _, qs = query.partition("?")
    rt = path
    params = [p.split("=", 1) for p in qs.split("&") if p]
    incl = [v for k, v in params if k == "_include"]
    crit = [(k, v) for k, v in params if not k.startswith("_include")]
    bad = [k for k, _ in crit if k.split(":")[0] in UNSUPPORTED.get(rt, set())]
    if bad:
        return None, bad
    pool = {(r["resourceType"], r["id"]): r for k, r in step["entries"] if k == kh}
    hits = [r for (t, _), r in pool.items() if t == rt and all(match(r, k, v) for k, v in crit)]
    inc = []
    for i in incl:
        src, field = i.split(":")
        for h in hits:
            f = {"patient": "subject", "encounter": "encounter", "subject": "subject"}[field]
            v = h.get(f)
            v = v[0] if isinstance(v, list) else v
            r = ref_of(v)
            if r:
                t, rid = r.split("/")
                x = pool.get((t, rid))
                if x and x not in inc and x not in hits:
                    inc.append(x)
    base = KH[kh]["base"]
    b = {"resourceType": "Bundle", "type": "searchset", "timestamp": step["t"], "total": len(hits),
         "link": [{"relation": "self", "url": f"{base}/{query}"}],
         "entry": [{"fullUrl": f"{base}/{r['resourceType']}/{r['id']}", "resource": r, "search": {"mode": "match"}}
                   for r in hits] +
                  [{"fullUrl": f"{base}/{r['resourceType']}/{r['id']}", "resource": r, "search": {"mode": "include"}}
                   for r in inc]}
    return b, []


# --- Subscription -------------------------------------------------------------------

def bedeutung(old, new):
    """Was der Konsument aus alter und neuer Version eines Encounters selbst ableiten muss."""
    if new["resourceType"] != "Encounter":
        if old is None:
            return "neu angelegt"
        ch = sorted(k for k in set(old) | set(new) if k != "meta" and old.get(k) != new.get(k))
        if new["resourceType"] == "Condition" and "verificationStatus" in ch:
            return f"Verifikationsstatus → {new['verificationStatus']['coding'][0]['code']}"
        return "geändert: " + ", ".join(ch)
    if old is None:
        return "Aufnahme bzw. neuer Abteilungskontakt (A01/A04, bei Abteilungswechsel A02)"
    so, sn = old["status"], new["status"]
    if sn == "onleave" and so != "onleave":
        return "Abwesenheit beginnt (A21)"
    if so == "onleave" and sn == "in-progress":
        return "Rückkehr aus Abwesenheit (A22)"
    if sn == "finished" and so != "finished":
        if "dischargeDisposition" in new.get("hospitalization", {}):
            return "Entlassung (A03): AK mit Entlassungsgrund beendet"
        if new["class"]["code"] == "AMB":
            return "ambulanter Kontakt beendet (A03)"
        return "AK beendet ohne Entlassungsgrund: Abteilungswechsel, nicht Entlassung (A02)"
    ch = sorted(k for k in set(old) | set(new) if k != "meta" and old.get(k) != new.get(k))
    if ch == ["location"]:
        return "Ortswechsel in derselben Abteilung (A02)"
    if ch == ["diagnosis"]:
        return "Diagnosen am Kontakt geändert (A08)"
    return "geändert: " + ", ".join(ch)


def subscription(uc, topic, filt, kh):
    return {"resourceType": "Subscription", "id": f"sub-{uc}",
            "meta": {"profile": ["https://gematik.de/fhir/isik/StructureDefinition/ISiKSubscription"]},
            "status": "active", "reason": f"Anwendungsfall {uc}",
            "criteria": ISIK_TOPIC + topic,
            "_criteria": {"extension": [{
                "url": "http://hl7.org/fhir/uv/subscriptions-backport/StructureDefinition/backport-filter-criteria",
                "valueString": filt}]},
            "channel": {"type": "rest-hook", "endpoint": f"https://{uc.lower()}.subsystem.de/fhir/notify",
                        "payload": "application/fhir+json",
                        "_payload": {"extension": [{
                            "url": "http://hl7.org/fhir/uv/subscriptions-backport/StructureDefinition/backport-payload-content",
                            "valueCode": "id-only"}]}}}


def notifications(uc, steps, topic, filt, kh, von, bis):
    rt = topic
    query = filt
    n = 0
    prev = {}
    out = []
    for s in steps:
        cur = {r["id"]: r for k, r in s["entries"] if k == kh and r["resourceType"] == rt}
        if s["i"] + 1 < von:
            prev = cur
            continue
        if s["i"] + 1 > bis:
            break
        res, _ = search(s, kh, query)
        hit_ids = {e["resource"]["id"] for e in res["entry"] if e["search"]["mode"] == "match"}
        for rid, (kind, _, ver) in s["changes"].items():
            if rid not in cur or kind == "gleich" or rid not in hit_ids:
                continue
            n += 1
            base = KH[kh]["base"]
            status = {"resourceType": "Parameters", "id": f"{uc}-status-{n}",
                      "meta": {"profile": ["https://gematik.de/fhir/isik/StructureDefinition/ISiKSubscriptionStatus"]},
                      "parameter": [
                          {"name": "subscription", "valueReference": {"reference": f"{base}/Subscription/sub-{uc}"}},
                          {"name": "topic", "valueCanonical": ISIK_TOPIC + topic},
                          {"name": "status", "valueCode": "active"},
                          {"name": "type", "valueCode": "event-notification"},
                          {"name": "events-since-subscription-start", "valueString": str(n)},
                          {"name": "notification-event", "part": [
                              {"name": "event-number", "valueString": str(n)},
                              {"name": "timestamp", "valueInstant": s["t"]},
                              {"name": "focus", "valueReference": {"reference": f"{base}/{rt}/{rid}"}}]}]}
            b = {"resourceType": "Bundle", "id": f"{uc}-notification-{n}",
                 "meta": {"profile": ["https://gematik.de/fhir/isik/StructureDefinition/ISiKSubscriptionNotification"]},
                 "type": "history", "timestamp": s["t"],
                 "entry": [{"fullUrl": f"urn:uuid:00000000-0000-4000-8000-{n:012d}", "resource": status,
                            "request": {"method": "GET", "url": f"{base}/Subscription/sub-{uc}/$status"},
                            "response": {"status": "200"}},
                           {"fullUrl": f"{base}/{rt}/{rid}",
                            "request": {"method": "POST" if kind == "neu" else "PUT", "url": f"{rt}/{rid}"},
                            "response": {"status": "201" if kind == "neu" else "200"}}]}
            out.append((s, rid, ver, bedeutung(prev.get(rid), cur[rid]), b))
        prev = cur
    return out


# --- Anwendungsfälle ----------------------------------------------------------------

UC = [
    {"id": "UC01", "beispiel": "beispiel-1", "kh": "A", "art": "query",
     "requests": [(3, "Encounter?location=Location/loc-iso&status=in-progress"),
                  (3, "Encounter?status=in-progress&class=IMP&_include=Encounter:patient"),
                  (5, "Encounter?status=in-progress&class=IMP&_include=Encounter:patient")]},
    {"id": "UC01b", "beispiel": "beispiel-2", "kh": "A", "art": "query",
     "requests": [(3, "Encounter?status=onleave&_include=Encounter:patient")]},
    {"id": "UC02", "beispiel": "beispiel-3", "kh": "A", "art": "query",
     "requests": [(4, "Encounter?patient=Patient/pat-3&status=in-progress&_include=Encounter:patient")]},
    {"id": "UC03", "beispiel": "beispiel-1", "kh": "A", "art": "subscription",
     "topic": "Condition", "filter": "Condition?patient=Patient/pat-1,Patient/pat-2", "von": 3, "bis": 4,
     "requests": [(4, "Condition?encounter=Encounter/ak-2,Encounter/ak-3&_include=Condition:encounter")]},
    {"id": "UC04", "beispiel": "beispiel-2", "kh": "A", "art": "query",
     "requests": [(2, "Encounter?patient=Patient/pat-a&status=in-progress"),
                  (2, "Condition?patient=Patient/pat-a&encounter=Encounter/ak-a")]},
    {"id": "UC05", "beispiel": "beispiel-2", "kh": "A", "art": "subscription",
     "topic": "Encounter", "filter": "Encounter?patient=Patient/pat-a", "von": 1, "bis": 5},
    {"id": "UC06", "beispiel": "beispiel-1", "kh": "A", "art": "subscription",
     "topic": "Encounter", "filter": "Encounter?patient=Patient/pat-1", "von": 1, "bis": 7},
    {"id": "UC06b", "beispiel": "beispiel-3", "kh": "A", "art": "subscription",
     "topic": "Encounter", "filter": "Encounter?patient=Patient/pat-3", "von": 1, "bis": 7},
    {"id": "UC07", "beispiel": "beispiel-1", "kh": "A", "art": "query",
     "requests": [(7, "Encounter?account:identifier=https://fhir.klinikum-beispielstadt.de/sid/abrechnungsnummer|F-2026-17300"),
                  (7, "Condition?encounter=Encounter/ak-2,Encounter/ak-4")]},
    {"id": "UC08", "beispiel": "beispiel-3", "kh": "A", "art": "query",
     "requests": [(7, "Procedure?patient=Patient/pat-3&_include=Procedure:encounter")]},
    {"id": "UC09", "beispiel": "beispiel-1", "kh": "A", "art": "query",
     "requests": [(7, "Account?patient=Patient/pat-1")]},
    {"id": "UC10", "beispiel": "beispiel-4", "kh": "A", "art": "query",
     "requests": [(2, "Encounter?patient=Patient/pat-4&status=in-progress&_include=Encounter:patient")]},
]


def dump(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n")


def main():
    shutil.rmtree(OUT, ignore_errors=True)
    snaps = snapshots()
    log = ["<!-- generiert von austausch.py -->"]
    for uc in UC:
        sz, steps = snaps[uc["beispiel"]]
        d = OUT / uc["id"]
        log.append(f"### {uc['id']} ({sz.kurz})\n")
        if uc["art"] == "subscription":
            sub = subscription(uc["id"], uc["topic"], uc["filter"], uc["kh"])
            dump(d / "subscription.json", sub)
            log.append(f"`POST Subscription` – Topic `{uc['topic']}`, Filter `{uc['filter']}`, Inhalt `id-only`\n")
            log.append("| # | t | Ereignis im Fallbeispiel | Fokus | Version | Was der Konsument ableiten muss |")
            log.append("|---|---|---|---|---|---|")
            for k, (s, rid, ver, bed, b) in enumerate(
                    notifications(uc["id"], steps, uc["topic"], uc["filter"], uc["kh"], uc["von"], uc["bis"]), 1):
                dump(d / f"notification-{k:02d}-t{s['i'] + 1}-{rid}.json", b)
                log.append(f"| {k} | t{s['i'] + 1} | {s['label']} | {rid} | v{ver} | {bed} |")
            log.append("")
        for k, (ti, q) in enumerate(uc.get("requests", []), 1):
            step = steps[ti - 1]
            b, bad = search(step, uc["kh"], q)
            if b is None:
                log.append(f"- t{ti}: `GET {q}` → **nicht unterstützt** (Suchparameter {', '.join(bad)} fehlt in ISiK 6)")
                continue
            dump(d / f"request-{k:02d}-t{ti}.json", b)
            ids = [e["resource"]["resourceType"] + "/" + e["resource"]["id"] + ("" if e["search"]["mode"] == "match" else " (include)")
                   for e in b["entry"]]
            log.append(f"- t{ti}: `GET {q}` → {b['total']} Treffer: {', '.join(ids) or '–'}")
        log.append("")
    (HERE / "austausch.md").write_text("\n".join(log) + "\n")
    print("ok")


if __name__ == "__main__":
    main()
