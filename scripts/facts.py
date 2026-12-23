"""Print the figures quoted in README.md and the chart titles, from data/.
    python3 scripts/facts.py
"""
import collections, csv, pathlib

D = pathlib.Path(__file__).resolve().parent.parent / "data"
load = lambda f: list(csv.DictReader(open(D / f)))
eu, c, s = load("european-union.csv"), load("countries.csv"), load("summary.csv")
n = lambda r, k="deaths": int(r[k])
ok = [r for r in eu if r["caution"] in ("", "too low")]
print("EU weeks", len(eu), eu[0]["week_start"], eu[-1]["week_start"], "| last without a caution", [r["week_start"] for r in eu if not r["caution"]][-1])
print("EU top 5", [(r["week_start"], n(r)) for r in sorted(eu, key=n, reverse=True)[:5]], "| bottom 3", [(r["week_start"], n(r)) for r in sorted(eu, key=n)[:3]])
summer = [r for r in eu if r["week_start"][5:7] in ("06", "07", "08") and not r["caution"]]
print("EU top June-August weeks", [(r["week_start"], n(r)) for r in sorted(summer, key=n, reverse=True)[:5]])
print("EU June 2026", [(r["week_start"], n(r), r["average_2015_to_2019"]) for r in eu if "2026-06-08" <= r["week_start"] <= "2026-07-13"])
now = {r["week_start"]: r for r in eu}
print("week of 22 June 2026: EU on the week before", f'{100 * (n(now["2026-06-22"]) / n(now["2026-06-15"]) - 1):.1f}%')
for m in range(1, 13):
    w = [n(r) for r in eu if 2015 <= int(r["year"]) <= 2019 and int(r["week_start"][5:7]) == m]
    print("EU average week 2015-2019, month", m, round(sum(w) / len(w)))
for g in ("DE", "FR", "BE", "NL"):
    own = [r for r in c if r["country_code"] == g and r["week_start"][5:7] in ("06", "07", "08") and not r["caution"]]
    print(g, "since", next(r["week_start"] for r in c if r["country_code"] == g), "top June-August weeks", [(r["week_start"], n(r)) for r in sorted(own, key=n, reverse=True)[:3]])
    a, b = ({r["week_start"]: r for r in own}[k] for k in ("2026-06-15", "2026-06-22"))
    print("  15 June -> 22 June 2026", {k: (n(a, k), n(b, k), f"{100 * (n(b, k) / n(a, k) - 1):.0f}%") for k in ("deaths", "under_65", "age_65_to_84", "age_85_and_over")})
print("pandemic peaks", [(r["country"], r["pandemic_peak_week"], r["pandemic_peak_deaths"], r["pandemic_peak_average_2015_to_2019"], r["pandemic_peak_times_average"])
                         for r in sorted(s, key=lambda r: -float(r["pandemic_peak_times_average"]))])
age = collections.defaultdict(lambda: [0, 0])
for r in c:
    if r["under_65"]:
        for k in ("under_65", "age_85_and_over"):
            age[r["country_code"], r["year"], k][0] += n(r, k)
            age[r["country_code"], r["year"], k][1] += n(r)
for g in ("DE", "ES", "PL", "SE", "BG", "RS"):
    print(g, [(y, k, f"{100 * age[g, y, k][0] / age[g, y, k][1]:.1f}%") for y in ("2000", "2025") for k in ("under_65", "age_85_and_over")])
print("rows with a caution", collections.Counter(r["caution"] for r in c), "| flags", collections.Counter(r["eurostat_flag"] for r in c))
print("cautions other than newest weeks", collections.Counter((r["country"], r["caution"]) for r in c if r["caution"] not in ("", "newest weeks")))
print("Eurostat's EU total furthest below the sum of countries", min((n(r, "deaths_eurostat_total") / n(r) - 1, r["week_start"], n(r), r["deaths_eurostat_total"]) for r in eu))
