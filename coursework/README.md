# Selected CISC7204 coursework

These two portfolio extensions build on Suggested Exercise 10 and Suggested Exercise 05.

| Case | Question | Notebook |
| --- | --- | --- |
| Multiple testing and false positives | How does testing more outcomes change the chance of a false positive? | [Notebook](multiple-testing/analysis.ipynb) |
| London and England house prices | How did London's house prices change relative to England from 1995 to 2019? | [Notebook](london-housing/analysis.ipynb) |

## Run locally

From the repository root, create a Python 3.11+ environment and install the dependencies. These notebooks were executed locally with Python 3.14.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r coursework/requirements.txt
jupyter notebook
```

Open either notebook in its case folder and choose **Restart Kernel and Run All Cells**. Both notebooks run offline with the included inputs and regenerate the chart in their respective case folders.

## Data provenance

The multiple-testing case generates synthetic p-values with a fixed seed. It uses no external input files.

The housing case uses the [UK House Price Index February 2020 release](https://www.gov.uk/government/statistical-data-sets/uk-house-price-index-data-downloads-february-2020). The included [CSV](london-housing/uk_hpi_monthly.csv) is an extract of the release's [Average price CSV](https://publicdata.landregistry.gov.uk/market-trend-data/house-price-index-data/Average-prices-2020-02.csv). It selects London (E12000007) and England (E92000001) for January 1995 through December 2019 and renames four source columns.

| Extract field | Source field | Meaning |
| --- | --- | --- |
| `date` | `Date` | First day of the reference month |
| `area` | `Region_Name` | London or England |
| `area_code` | `Area_Code` | Official area identifier |
| `average_price_gbp` | `Average_Price` | Published mix-adjusted average-price estimate in nominal pounds |

Contains HM Land Registry data © Crown copyright and database right 2020. This data is licensed under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). See HM Land Registry's [republishing guidance](https://www.gov.uk/government/publications/about-the-uk-house-price-index/about-the-uk-house-price-index#republishing-data).
