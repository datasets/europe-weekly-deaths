"""Build data/ from archive/: deaths by country and week, the EU total by week, and a summary for each country.
    python3 scripts/build.py        (standard library only)
"""
import csv, datetime, json, pathlib, statistics

ROOT = pathlib.Path(__file__).resolve().parent.parent
NAMES = {"EU27_2020": "European Union", "CZ": "Czechia", "TR": "Türkiye"}
EU = "BE BG CZ DK DE EE IE EL ES FR HR IT CY LV LT LU HU MT NL AT PL PT RO SI SK FI SE".split()
AGES = {"age_65_to_84": ["Y65-69", "Y70-74", "Y75-79", "Y80-84"], "age_85_and_over": ["Y85-89", "Y_GE90"]}
FLAGS = {None: "none", "p": "provisional", "e": "estimated", "b": "break in series", "ep": "estimated", "pe": "estimated"}
NEWEST = 8            # provisional weeks at the end of each series that we call too new to rely on
BASE = range(2015, 2020)


def stop(why):
    raise SystemExit(f"build: {why}")


d = json.loads((ROOT / "archive" / "demo_r_mwk_05.json").read_text())
ids, size = d["id"], d["size"]
if ids != ["freq", "age", "sex", "unit", "geo", "time"]:
    stop(f"the table's dimensions changed: {ids}")
codes = {k: sorted(d["dimension"][k]["category"]["index"], key=d["dimension"][k]["category"]["index"].get) for k in ids}
if codes["sex"] != ["T"] or codes["unit"] != ["NR"] or codes["freq"] != ["W"]:
    stop("the sex, unit or frequency isn't what was asked for")
if set(codes["age"]) != {"TOTAL", "UNK", *AGES["age_65_to_84"], *AGES["age_85_and_over"]}:
    stop(f"the age groups changed: {codes['age']}")
value, flag = {}, {}
for i, v in d["value"].items():
    n, key = int(i), {}
    for k, s in zip(reversed(ids), reversed(size)):
        key[k] = codes[k][n % s]
        n //= s
    if v != int(v) or v < 0:
        stop(f"{key}: {v}")
    value[key["geo"], key["time"], key["age"]] = int(v)
    if key["age"] == "TOTAL":
        f = d.get("status", {}).get(i)
        if f not in FLAGS:
            stop(f"new flag {f!r}")
        flag[key["geo"], key["time"]] = FLAGS[f]


def monday(t):
    """2020-W53 -> 28 December 2020. Fails if the year has no such ISO week."""
    return datetime.date.fromisocalendar(int(t[:4]), int(t[6:]), 1)


names = {g: NAMES.get(g, d["dimension"]["geo"]["category"]["label"][g]) for g in codes["geo"]}
total = {g: {} for g in codes["geo"]}
for (g, t, a), v in value.items():
    if a == "TOTAL":
        total[g][monday(t)] = (t, v)
total = {g: dict(sorted(w.items())) for g, w in total.items() if w}
places = sorted((g for g in total if g != "EU27_2020"), key=names.get)
if len(places) < 35 or set(EU) - set(places) or "EU27_2020" not in total:
    stop(f"only {len(places)} countries")


# The EU total is the 27 countries added up, for weeks when all have a figure. Eurostat's own total isn't always updated when a
# country's figures are, and is up to 4% lower for the middle of 2024. It's kept beside ours.
published = total.pop("EU27_2020")
total["EU"] = {m: (t, sum(total[g][m][1] for g in EU)) for m, (t, v) in published.items() if all(m in total[g] for g in EU)}
if set(total["EU"]) != set(published):
    stop("Eurostat gives an EU total for a week when a country is missing")
for m, (t, v) in published.items():
    flag["EU", t] = flag["EU27_2020", t]
    if abs(total["EU"][m][1] / v - 1) > 0.05:
        stop(f"EU {t}: {total['EU'][m][1]} from the countries, {v} from Eurostat")


def doubts(g):
    """Which weeks not to rely on, and why. Compares each week with the middle value of the three weeks either side."""
    days, out, off = list(total[g]), {}, {}
    for i, m in enumerate(days):
        near = [total[g][x][1] for x in days[max(0, i - 3):i] + days[i + 1:i + 4]]
        mid, v = statistics.median(near), total[g][m][1]
        turn = int(total[g][m][0][6:]) in (52, 53, 1)
        if mid >= 100 and v < 0.75 * mid and mid - v > (3 if turn else 5) * mid ** 0.5:
            out[m], off[m] = "too low", v - mid
        elif turn and mid >= 1000 and v > 1.25 * mid and v > 1.1 * max(near):
            out[m], off[m] = "too high", v - mid
        if m in days[-NEWEST:] and flag[g, total[g][m][0]] != "none":
            out[m] = "newest weeks"
    return out, off


doubt, off = {}, {}
for g in total:
    doubt[g], off[g] = doubts(g)
for m in total["EU"]:   # an EU week is doubtful too if doubtful countries move it by more than 0.5%
    gap = sum(off[g].get(m, 0) for g in EU)
    if m not in doubt["EU"] and abs(gap) > 0.005 * total["EU"][m][1]:
        doubt["EU"][m] = "too low" if gap < 0 else "too high"


def usual(g, m):
    """Average deaths in the same ISO week of 2015 to 2019, without doubtful weeks. Week 53 is compared with week 52."""
    w, got = min(int(total[g][m][0][6:]), 52), []
    if m.isocalendar()[0] < 2020:
        return None
    for y in BASE:
        x = datetime.date.fromisocalendar(y, w, 1)
        if x not in total[g]:
            return None
        if x not in doubt[g]:
            got.append(total[g][x][1])
    return sum(got) / len(got) if len(got) >= 4 else None


def line(g, m):
    t, v = total[g][m]
    u = usual(g, m)
    return [m.isoformat(), int(t[:4]), int(t[6:]), v, "" if u is None else f"{u:.0f}", flag[g, t], doubt[g].get(m, "")]


rows, summary = [], []
for g in places:
    for m in total[g]:
        t, v = total[g][m]
        old = [sum(value[g, t, a] for a in c) if all((g, t, a) in value for a in c) else None for c in AGES.values()]
        if None in old:
            ages = ["", "", "", ""]
        else:
            unk = value.get((g, t, "UNK"), 0)
            ages = [v - sum(old) - unk, *old, unk]
            if ages[0] < 0:
                stop(f"{names[g]} {t}: age groups add up to more than the total")
        r = line(g, m)
        rows.append([names[g], g, *r[:4], *ages, *r[4:]])
    good = [m for m in total[g] if m not in doubt[g]]
    top = max(good, key=lambda m: total[g][m][1])
    covid = [(total[g][m][1] / usual(g, m), m) for m in good if datetime.date(2020, 3, 1) <= m <= datetime.date(2021, 12, 31) and usual(g, m)]
    r, p = max(covid)
    summary.append([names[g], g, "yes" if g in EU else "no", next(iter(total[g])).isoformat(), good[-1].isoformat(), total[g][good[-1]][1], top.isoformat(), total[g][top][1],
                    p.isoformat(), total[g][p][1], f"{usual(g, p):.0f}", f"{r:.2f}"])
eu = [[*(r := line("EU", m))[:4], published[m][1], *r[4:]] for m in total["EU"]]
for g in EU:
    days = list(total[g])
    if (days[-1] - days[0]).days // 7 + 1 != len(days):
        stop(f"weeks missing inside {names[g]}'s series")


def write(file, head, out, key):
    if len({tuple(r[i] for i in key) for r in out}) != len(out):
        stop(f"{file}: repeated keys")
    (ROOT / "data").mkdir(exist_ok=True)
    with open(ROOT / "data" / file, "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(head)
        w.writerows(out)
    print(file, len(out))


WEEK, REST = ["week_start", "year", "week", "deaths"], ["average_2015_to_2019", "eurostat_flag", "caution"]
write("european-union.csv", WEEK + ["deaths_eurostat_total"] + REST, eu, (0,))
write("countries.csv", ["country", "country_code", *WEEK, "under_65", *AGES, "age_unknown", *REST], rows, (1, 2))
write("summary.csv", ["country", "country_code", "eu_member", "first_week", "latest_week", "latest_deaths", "highest_week", "highest_deaths",
                      "pandemic_peak_week", "pandemic_peak_deaths", "pandemic_peak_average_2015_to_2019", "pandemic_peak_times_average"], summary, (1,))
