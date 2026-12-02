# Population ageing and facility provision in Macao

**CISC7204 Semester Project · Class M, Team 01 · Completed**

Across Macao's 23 land statistical zones, how does the share of residents aged 65 and over relate to the provision of elderly services, pharmacies, clinics, and parks? The analysis compares provision per square kilometre and per 1,000 older residents.

This portfolio presents a reproducible extract of the team project. Ding Huiyuan served as the analyst. Her work included acquiring and validating official records, cleaning data, harmonizing the statistical zones, matching facility points to zones, constructing indicators, and testing correlations and sensitivity to co-located records. The study and original final archive are shared Team 01 work.

## Data sources and use

- [DSEC 2021 Population Census](https://www.dsec.gov.mo/CensosWebDB/) supplied the population counts and counts for residents aged 65 and over.
- [Macao Map](https://webmap.gis.gov.mo/) supplied the statistical-zone boundaries and facility layers for [elderly services](https://webmap.gis.gov.mo/arcgis/rest/services/WebMap/MacauMap_T_POI/MapServer/54), [pharmacies](https://webmap.gis.gov.mo/arcgis/rest/services/WebMap/MacauMap_T_POI/MapServer/23), and [clinics](https://webmap.gis.gov.mo/arcgis/rest/services/WebMap/MacauMap_T_POI/MapServer/42).
- The Municipal Affairs Bureau supplied the [parks and gardens register](https://data.gov.mo/Detail?id=12916045-4895-408c-bfe5-c923af422e12).

The study matched facility records retrieved on 29 October 2026 to the 2021 statistical geography. The team followed the census geography for the merged zones and excluded the census water zone and facilities outside the study area. The included [zone summary](zone_summary.csv) is a derived table with one row per land zone. It records the zone name, resident count, count aged 65+, area in km², and the combined count of the four facility types. This extract publishes aggregate results with source attribution. Redistribution permissions for the underlying directories and point layers have not been established for this portfolio, so obtaining raw inputs requires going to their respective agencies.

## Methods and findings

The Python script checks the 23-zone input, calculates the share aged 65+, and calculates the two facility rates. It uses pandas, SciPy and Matplotlib to compute Pearson and Spearman correlations and draw one scatter plot per denominator. Each dot is one statistical zone.

| Provision measure | Pearson r | Two-sided p | Spearman ρ |
| --- | ---: | ---: | ---: |
| Facilities per km² | 0.411 | 0.0514 | 0.456 |
| Facilities per 1,000 residents aged 65+ | −0.042 | 0.8484 | 0.123 |

![Elderly population share and facilities per square kilometre, with one dot per zone.](figures/area_density.png)

Facility density per km² showed a moderate positive Pearson association. Its p-value was just above 0.05.

![Elderly population share and facilities per 1,000 older residents, with one dot per zone.](figures/supply_per_1000.png)

The population-standardized comparison showed little linear association. The two views describe different aspects of supply and neither directly measures access.

## Limitations

The study compares population from 2021 with facilities recorded in 2026. Facility counts give each site equal weight and omit capacity, route barriers and walking time. In the full team study, area density showed spatial clustering, so independence-based p-values should be read cautiously.

## Reproduce the comparison

Clone the repository and run these commands from its root with Python 3.12 or later (tested on Python 3.14):

```bash
python -m venv .venv
# macOS or Linux
source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r semester-project/requirements.txt
python semester-project/analysis.py
```

This regenerates `results.csv` and both figures from the supplied aggregate snapshot without network access. This reproduction starts after the team's spatial join. The two denominators are recomputed from the source counts and area at full precision. See the [published portfolio](https://dinghuiyuan-mc635708.github.io/data-science-portfolio/#population-ageing-and-facility-provision-in-macao) for the project summary and [AI assistance record](../AI_USAGE.md) for disclosure.
