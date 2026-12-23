"""Download Eurostat's deaths by week, country and age group, both sexes together (table demo_r_mwk_05).
    python3 scripts/fetch.py        (standard library only)

Writes archive/demo_r_mwk_05.json (JSON-stat, about 5 MB) and archive/sources.json.
"""
import datetime, hashlib, json, pathlib, time, urllib.request

ARCHIVE = pathlib.Path(__file__).resolve().parent.parent / "archive"
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets)"
# The EU, its members, EFTA and candidate countries. Eurostat also has the United Kingdom (2015 to 2020), Armenia and Andorra,
# but doesn't allow commercial reuse of figures for countries outside those groups.
GEO = ("EU27_2020 BE BG CZ DK DE EE IE EL ES FR HR IT CY LV LT LU HU MT NL AT PL PT RO SI SK FI SE NO CH LI IS "
       "RS TR ME MK AL BA UA MD GE").split()
# Everyone, the groups from 65 up, and age unknown. Under 65 is worked out from these in build.py, because Germany
# doesn't publish the youngest groups.
AGE = "TOTAL Y65-69 Y70-74 Y75-79 Y80-84 Y85-89 Y_GE90 UNK".split()
URL = ("https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/demo_r_mwk_05?format=JSON&lang=en&sex=T"
       + "".join(f"&age={a}" for a in AGE) + "".join(f"&geo={g}" for g in GEO))

for attempt in range(1, 6):
    try:
        with urllib.request.urlopen(urllib.request.Request(URL, headers={"User-Agent": UA}), timeout=240) as r:
            body = r.read()
        break
    except Exception as e:  # noqa: BLE001 - retry network errors, then fail loudly
        if attempt == 5:
            raise SystemExit(f"fetch: {e}")
        time.sleep(15 * attempt)
d = json.loads(body)
if len(d.get("value", {})) < 300000:
    raise SystemExit("fetch: Eurostat returned fewer figures than expected")
ARCHIVE.mkdir(exist_ok=True)
(ARCHIVE / "demo_r_mwk_05.json").write_bytes(body)
(ARCHIVE / "sources.json").write_text(json.dumps({"retrieved": datetime.date.today().isoformat(), "userAgent": UA, "files": [
    {"name": "demo_r_mwk_05.json", "url": URL, "bytes": len(body), "updatedByEurostat": d["updated"], "sha256": hashlib.sha256(body).hexdigest()}]}, indent=2) + "\n")
print(len(d["value"]), "figures, updated", d["updated"])
