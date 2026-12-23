# Fact sheet (excluded from DataHub sync)

Run `python3 scripts/facts.py` to print these again. Retrieved 23 December 2026. Summer means weeks starting in June, July or August, without a caution.

Causes: the heat link for late June 2026 comes from Destatis (press release 248 of 14 July 2026, which gave about 23,900 deaths for that week in Germany; Eurostat now has 24,641) and Santé publique France (at least 5,764 excess deaths, all causes, 17 June to 2 July 2026; a first estimate, no medical causes). The pandemic link comes from Eurostat's article "Weekly death statistics".

How the newest weeks were chosen: Eurostat's completeness table (Data Coverages, linked from its metadata, no date on it) gives 68.5% for Finland's newest week, 71% for Romania's and 85% for Switzerland's. From the ninth-newest week on, every country with an estimate is at 98% or more. It gives none for Lithuania and Poland, whose coverage varies.

Weekly against yearly: weekly deaths added up by ISO year and scaled to 365.25 days, against Eurostat's yearly deaths (demo_gind, retrieved 23 December 2026). Within 1% in most countries and years. Sweden is 3.9% below in 2023 and 4.2% below in 2024 and 2025, Austria about 2% below, Italy about 1.6% above up to 2019, Serbia 8.5% below in 2025 (its faulty weeks), Ireland 5.2% below in 2025.

The totals in demo_r_mwk_05 were checked against demo_r_mwk_ts (deaths by week and sex): the same for every country and week except 8 weeks in Romania.

```
EU weeks 613 2014-12-29 2026-09-21 | last without a caution 2026-07-27
EU top 5 [('2020-03-30', 127509), ('2021-01-18', 125135), ('2020-11-30', 125082), ('2020-11-09', 124623), ('2020-11-23', 124412)] | bottom 3 [('2015-08-17', 76434), ('2017-09-04', 77476), ('2016-09-19', 77603)]
EU top June-August weeks [('2026-06-22', 102154), ('2022-07-18', 101916), ('2022-07-25', 99298), ('2022-08-01', 96741), ('2026-06-29', 96038)]
EU June 2026 [('2026-06-08', 81827, '81043'), ('2026-06-15', 85269, '82047'), ('2026-06-22', 102154, '81450'), ('2026-06-29', 96038, '83026'), ('2026-07-06', 86454, '81758'), ('2026-07-13', 86335, '82086')]
week of 22 June 2026: EU on the week before 19.8%
EU average week 2015-2019, month 1 105067
EU average week 2015-2019, month 2 102401
EU average week 2015-2019, month 3 95859
EU average week 2015-2019, month 4 87557
EU average week 2015-2019, month 5 83166
EU average week 2015-2019, month 6 81839
EU average week 2015-2019, month 7 82804
EU average week 2015-2019, month 8 80738
EU average week 2015-2019, month 9 80415
EU average week 2015-2019, month 10 85413
EU average week 2015-2019, month 11 87895
EU average week 2015-2019, month 12 94545
DE since 2000-01-03 top June-August weeks [('2026-06-22', 24641), ('2026-06-29', 22586), ('2022-07-18', 20987)]
  15 June -> 22 June 2026 {'deaths': (18315, 24641, '35%'), 'under_65': (2309, 3274, '42%'), 'age_65_to_84': (7970, 10447, '31%'), 'age_85_and_over': (8036, 10920, '36%')}
FR since 2012-12-31 top June-August weeks [('2026-06-22', 16575), ('2022-07-18', 13368), ('2022-07-11', 12812)]
  15 June -> 22 June 2026 {'deaths': (11678, 16575, '42%'), 'under_65': (1690, 2617, '55%'), 'age_65_to_84': (4727, 6780, '43%'), 'age_85_and_over': (5261, 7178, '36%')}
BE since 2000-01-03 top June-August weeks [('2026-06-22', 3155), ('2020-08-10', 2882), ('2026-06-29', 2523)]
  15 June -> 22 June 2026 {'deaths': (1961, 3155, '61%'), 'under_65': (248, 472, '90%'), 'age_65_to_84': (871, 1382, '59%'), 'age_85_and_over': (842, 1301, '55%')}
NL since 2000-01-03 top June-August weeks [('2026-06-22', 3629), ('2026-06-29', 3394), ('2026-07-06', 3257)]
  15 June -> 22 June 2026 {'deaths': (3144, 3629, '15%'), 'under_65': (397, 451, '14%'), 'age_65_to_84': (1526, 1759, '15%'), 'age_85_and_over': (1221, 1419, '16%')}
pandemic peaks [('Liechtenstein', '2020-12-21', '16', '3', '4.71'), ('Spain', '2020-03-30', '20967', '8119', '2.58'), ('Albania', '2020-11-09', '925', '392', '2.36'), ('Romania', '2021-10-18', '11641', '5036', '2.31'), ('Bulgaria', '2020-11-23', '4739', '2105', '2.25'), ('Poland', '2020-11-02', '16244', '7497', '2.17'), ('Serbia', '2020-11-30', '4090', '1924', '2.13'), ('Slovenia', '2020-11-23', '792', '372', '2.13'), ('Czechia', '2020-11-02', '4238', '2037', '2.08'), ('Belgium', '2020-04-06', '4292', '2095', '2.05'), ('Slovakia', '2021-12-06', '1897', '976', '1.94'), ('Montenegro', '2021-03-15', '232', '120', '1.93'), ('Italy', '2020-03-23', '23457', '12686', '1.85'), ('Luxembourg', '2020-11-23', '134', '74', '1.81'), ('Croatia', '2021-11-22', '1720', '956', '1.80'), ('Latvia', '2021-10-25', '921', '522', '1.77'), ('Portugal', '2021-01-18', '5039', '2859', '1.76'), ('Hungary', '2021-03-29', '4534', '2592', '1.75'), ('Lithuania', '2020-12-14', '1371', '783', '1.75'), ('Netherlands', '2020-04-06', '4982', '2845', '1.75'), ('Cyprus', '2020-05-18', '185', '107', '1.72'), ('Georgia', '2020-11-30', '1646', '956', '1.72'), ('Greece', '2021-08-02', '3895', '2345', '1.66'), ('Switzerland', '2020-11-16', '2109', '1276', '1.65'), ('France', '2020-03-30', '19052', '11611', '1.64'), ('Malta', '2021-06-28', '94', '59', '1.60'), ('Austria', '2020-11-30', '2544', '1603', '1.59'), ('Iceland', '2021-11-08', '58', '38', '1.51'), ('Ireland', '2020-04-06', '898', '601', '1.49'), ('Estonia', '2021-11-22', '416', '281', '1.48'), ('Sweden', '2020-04-06', '2569', '1747', '1.47'), ('Germany', '2020-12-21', '25554', '18346', '1.39'), ('Norway', '2021-12-06', '1051', '826', '1.27'), ('Finland', '2021-12-06', '1300', '1058', '1.23'), ('Denmark', '2021-12-20', '1286', '1056', '1.22')]
DE [('2000', 'under_65', '20.5%'), ('2000', 'age_85_and_over', '31.9%'), ('2025', 'under_65', '12.8%'), ('2025', 'age_85_and_over', '43.8%')]
ES [('2000', 'under_65', '18.0%'), ('2000', 'age_85_and_over', '30.7%'), ('2025', 'under_65', '13.1%'), ('2025', 'age_85_and_over', '47.5%')]
PL [('2000', 'under_65', '30.5%'), ('2000', 'age_85_and_over', '18.2%'), ('2025', 'under_65', '18.7%'), ('2025', 'age_85_and_over', '30.1%')]
SE [('2000', 'under_65', '13.6%'), ('2000', 'age_85_and_over', '36.9%'), ('2025', 'under_65', '8.8%'), ('2025', 'age_85_and_over', '45.1%')]
BG [('2000', 'under_65', '25.1%'), ('2000', 'age_85_and_over', '15.9%'), ('2025', 'under_65', '19.3%'), ('2025', 'age_85_and_over', '25.2%')]
RS [('2000', 'under_65', '26.1%'), ('2000', 'age_85_and_over', '12.9%'), ('2025', 'under_65', '16.7%'), ('2025', 'age_85_and_over', '25.3%')]
rows with a caution Counter({'': 40706, 'newest weeks': 272, 'too low': 26, 'too high': 1}) | flags Counter({'none': 35258, 'provisional': 5747})
cautions other than newest weeks Counter({('Serbia', 'too low'): 13, ('Albania', 'too low'): 3, ('Finland', 'too low'): 2, ('Montenegro', 'too low'): 2, ('Slovenia', 'too low'): 2, ('Georgia', 'too low'): 1, ('Lithuania', 'too low'): 1, ('Netherlands', 'too low'): 1, ('Netherlands', 'too high'): 1, ('Slovakia', 'too low'): 1})
Eurostat's EU total furthest below the sum of countries (-0.03831711242240787, '2024-07-15', 91343, '87843')
```
