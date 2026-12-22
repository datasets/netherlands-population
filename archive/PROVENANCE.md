# Provenance

Raw responses from the Statistics Netherlands (CBS) OData v4 service, saved by `python3 scripts/build.py --archive` on 2026-12-22.

- `85524NED-observations.json`: https://datasets.cbs.nl/odata/v1/CBS/85524NED/Observations (filtered to the measures listed in `scripts/build.py`), sha256 `98def95d76857f4350ce7617db77bfbe848e209a9918ebfb4149c592664a317b`
- `85722NED-observations.json`: https://datasets.cbs.nl/odata/v1/CBS/85722NED/Observations (filtered to the measures listed in `scripts/build.py`), sha256 `fa850b22d7201af707c325442c6e703fa3d2c7a9577007ec7dab63316f33669e`
- `37979ned-observations.json`: https://datasets.cbs.nl/odata/v1/CBS/37979ned/Observations (filtered to the measures listed in `scripts/build.py`), sha256 `8ce9ff4f7d27f0a218df0b1ae7f274b67473960e671a5cf2e77df019470122cc`

Table 85524NED was last changed on 8 September 2026 and is marked final. It is the Dutch edition of table 85524ENG.

Licence, read 2026-12-22 at https://www.cbs.nl/en-gb/about-us/website/copyright: "Unless otherwise stated, the content of this website is subject to Creative Commons Attribution (CC BY 4.0)." The metadata of all three tables gives https://creativecommons.org/licenses/by/4.0/ as the licence.

Automated access: https://www.cbs.nl/en-gb/our-services/open-data says the OData interfaces "enable users to use data in automated processes". `datasets.cbs.nl` has no robots.txt. The older service at `opendata.cbs.nl` disallows `/ODataAPI/OData/*` in its robots.txt, so the build does not use it.
