In the week of 22 June 2026 about 102,000 people died in the European Union, a fifth more than the week before, in the middle of a heatwave. This dataset gives the number of deaths each week in 35 European countries, from any cause, by broad age group. Two thirds of the countries go back to 2000.

Updated quarterly. The latest figures run to autumn 2026, but the newest eight weeks for each country may still rise.

## What stands out

- **The week of 22 June 2026 had more deaths than any other summer week in Germany, Belgium and the Netherlands,** in figures that start in 2000. It was also the highest in France, but France's figures start in 2013, so they miss the 2003 heatwave. In one week deaths rose from about 18,000 to 25,000 in Germany and from 12,000 to 17,000 in France. Health and statistics agencies in [Germany](https://www.destatis.de/EN/Press/2026/07/PE26_248_126.html) and [France](https://www.santepubliquefrance.fr/presse/5-764-deces-en-exces-en-france-durant-la-periode-de-canicule-du-17-juin-au-2-juillet) linked the rise to the heat.
- **Across the EU it matched the worst week of July 2022,** when about 102,000 people also died. A normal week in late June is about 81,000, going by 2015 to 2019.
- **The highest week of all was the one starting 30 March 2020,** early in the [Covid-19 pandemic](https://ec.europa.eu/eurostat/statistics-explained/index.php?title=Weekly_death_statistics). About 128,000 people died in the EU that week, 21,000 of them in Spain, where 8,000 would have been usual.
- **Countries had their worst weeks at different times.** Spain, France and Italy peaked in late March or early April 2020, Poland and Czechia in November 2020, and Romania in October 2021. In Denmark, Finland and Norway deaths never went more than about 30% above the 2015 to 2019 average for the week in 2020 or 2021.
- **More people die in winter.** An average January week in 2015 to 2019 had about 105,000 deaths in the EU, against 80,000 in September.

## Data

- `data/european-union.csv`: deaths each week in the 27 EU countries together, since 2015.
- `data/countries.csv`: deaths by country and week, with the numbers under 65, 65 to 84, and 85 and over.
- `data/summary.csv`: one row per country, with its first, latest and highest weeks.

Weeks run from Monday to Sunday and `week_start` is the Monday. Week numbers follow the ISO calendar, so week 1 can begin in late December, and 2004, 2009, 2015 and 2020 have 53 weeks. For weeks since 2020 we add the average for the same week of 2015 to 2019. Week 53 is compared with week 52.

## Caveats

- **The newest weeks are too low in some countries.** Deaths are registered late, by different amounts. We mark the latest eight weeks of each country as `newest weeks` in the `caution` column and leave them out of the text and charts. By the ninth week [Eurostat estimates](https://ec.europa.eu/eurostat/cache/metadata/en/demomwk_esms.htm) that countries' figures are at least 98% complete, where it gives an estimate.
- **Most figures since 2025, and some earlier ones, are provisional.** `eurostat_flag` shows Eurostat's own marking.
- **Some weeks are clearly wrong.** We mark 27 as `too low` or `too high` because they are far out of line with the weeks around them. Almost half are in Serbia, which also has no figures for nine weeks of 2026. Most of the others fall at New Year. The numbers are left as published.
- **The 2015 to 2019 average is not adjusted for a growing or ageing population.** So a gap from it isn't a measure of extra deaths, above all in recent years. For that, see [excess deaths in Europe](https://datahub.io/core/europe-excess-deaths).
- **Our EU total is the 27 countries added up.** Eurostat's own total, kept beside it, is up to 4% lower in mid-2024 because it doesn't match the latest country figures.
- **Weeks don't add up exactly to yearly totals.** Sweden leaves out deaths when the week isn't known, so its weeks come to about 4% less than its yearly count.
- **Countries start and stop at different times.** Italy starts in 2011, France in 2013, Greece and Romania in 2015. Albania stops in 2021 and Georgia in 2020. Ireland gives no ages.
- **The United Kingdom is left out,** and so are Armenia and Andorra, because Eurostat doesn't allow commercial reuse of figures for countries outside the EU, its candidates and the European Free Trade Association. Eurostat has no weekly figures for Kosovo, Türkiye or Ukraine.

The data doesn't say why deaths rise or fall.

## Source and licence

Source: Eurostat, [deaths by week, sex and 5-year age group](https://ec.europa.eu/eurostat/databrowser/view/demo_r_mwk_05/default/table?lang=en) (table demo_r_mwk_05), updated 16 December 2026 and retrieved 23 December 2026.

Licence: free to reuse with credit. [Eurostat's notice](https://ec.europa.eu/eurostat/help/copyright-notice) says: "Reuse of statistical data, metadata, publications, and other dissemination tools published on this website for commercial or non-commercial purposes is authorised provided the source is acknowledged." The age groups, averages, EU total and cautions are DataHub's, and Eurostat is not responsible for them or for this version. DataHub's own work is offered under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

See also [causes of death in Europe](https://datahub.io/core/europe-causes-of-death).

## Upkeep

Living: a [GitHub Actions workflow](https://github.com/datasets/europe-weekly-deaths/blob/main/.github/workflows/update.yml) downloads the table on the 22nd of February, March, June, September and December, after Eurostat's quarterly updates. The build stops if the table's shape changes, a country disappears or the EU total stops matching. To refresh by hand, run `scripts/fetch.py` and then `scripts/build.py` (Python 3, standard library only).
