"""Build the Netherlands' population, births, deaths and migration every year since 1900 from Statistics Netherlands (CBS)
open data, through its OData v4 service at datasets.cbs.nl.

Tables: 85524NED (population, households and population dynamics from 1899; figures in thousands), and 85722NED (births)
and 37979ned (deaths) for exact counts since 1950.
Writes data/population.csv, data/population-by-age.csv and data/births-deaths-exact.csv.
Standard library only. Run: python3 scripts/build.py   (add --archive to also save the raw responses in archive/)
"""
import csv
import json
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
API = "https://datasets.cbs.nl/odata/v1/CBS"
UA = "DataHub (+https://datahub.io)"

# column: (CBS measure code, title CBS gives it, unit CBS gives it, factor to our unit)
K, ONE = "x 1 000", None
MAIN = {
    "population": ("T001038_2", "Mannen en vrouwen", K, 1000),
    "men": ("3000_1", "Mannen", K, 1000),
    "women": ("4000_1", "Vrouwen", K, 1000),
    "births": ("D000128_1", "Levend geboren kinderen", K, 1000),
    "deaths": ("M000134_1", "Overledenen", K, 1000),
    "natural_increase": ("M000315", "Geboorteoverschot", K, 1000),
    "immigration": ("M000167_1", "Immigratie", K, 1000),
    "emigration": ("M000168_1", "Emigratie inclusief administratieve c...", K, 1000),
    "emigration_reported": ("M000169_2", "Totaal emigratie exclusief administra...", K, 1000),
    "net_migration": ("M000244", "Migratiesaldo inclusief administrati...", K, 1000),
    "population_growth": ("M000101_1", "Totale bevolkingsgroei", K, 1000),
    "birth_rate": ("D000128_4", "Levend geboren kinderen, relatief", "per 1 000 inwoners", ONE),
    "death_rate": ("M000134_3", "Overledenen, relatief", "per 1 000 inwoners", ONE),
    "fertility_rate": ("M000174", "Gemiddeld kindertal per vrouw", "aantal", ONE),
    "life_expectancy_men": ("M007268", "Levensverwachting bij geboorte: mannen", "jaar", ONE),
    "life_expectancy_women": ("M007269", "Levensverwachting bij geboorte: vrouwen", "jaar", ONE),
    "infant_mortality_rate": ("A028285_2", "Sterfte < 1 jaar na de geboorte, rela...", "per 1 000 levend geboren kinderen", ONE),
}
AGES = {
    "0-19": ("80000", "0 tot 20 jaar", K, 1000),
    "20-44": ("53988", "20 tot 45 jaar", K, 1000),
    "45-64": ("53715_1", "45 tot 65 jaar", K, 1000),
    "65-79": ("53950_1", "65 tot 80 jaar", K, 1000),
    "80 and over": ("21700_1", "80 jaar of ouder", K, 1000),
}
AT_START = {"population", "men", "women"}  # 1 January figures; the rest cover the whole year


def get(path, params=None, save=None):
    url = f"{API}/{path}" + ("?" + urllib.parse.urlencode(params, quote_via=urllib.parse.quote) if params else "")
    for attempt in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=120) as r:
                body = r.read()
            break
        except OSError:
            if attempt == 3:
                raise
            time.sleep(10 * (attempt + 1))
    if save and "--archive" in sys.argv:
        (ROOT / "archive" / save).write_bytes(body)
    d = json.loads(body)
    assert "@odata.nextLink" not in d, "response is paged: " + url
    time.sleep(1)
    return d


def table(tid, wanted, extra=""):
    """{(column, year): value} for the wanted measures, after checking CBS still gives them the same title and unit."""
    codes = {m["Identifier"]: m for m in get(f"{tid}/MeasureCodes")["value"]}
    for col, (code, title, unit, _) in wanted.items():
        m = codes[code]
        assert (m["Title"], m["Unit"]) == (title, unit), (tid, col, m["Title"], m["Unit"])
    col_of = {spec[0]: (col, spec[3]) for col, spec in wanted.items()}
    flt = "(" + " or ".join(f"Measure eq '{c}'" for c in col_of) + ")" + extra
    out = {}
    for o in get(f"{tid}/Observations", {"$filter": flt}, f"{tid}-observations.json")["value"]:
        assert o["Perioden"].endswith("JJ00"), o
        if o["Value"] is None:
            continue
        col, factor = col_of[o["Measure"]]
        key = (col, int(o["Perioden"][:4]))
        assert key not in out, key
        out[key] = round(o["Value"] * factor) if factor else o["Value"]
    return out


def write(name, header, rows):
    with open(ROOT / "data" / name, "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(["" if v is None else v for v in r] for r in rows)


def main():
    status = {p["Identifier"]: p["Status"] for p in get("85524NED/PeriodenCodes")["value"]}
    assert set(status.values()) == {"Definitief"}, "table now carries provisional years: say so on the page"
    d = table("85524NED", {**MAIN, **AGES})
    years = sorted({y for c, y in d if c == "population"})
    last = years[-1]
    assert years == list(range(1900, last + 1)) and last >= 2026, (years[0], last)
    for c in MAIN:
        end = last if c in AT_START else last - 1
        have = [y for cc, y in d if cc == c]
        assert max(have) == end, (c, max(have))
        if c not in ("life_expectancy_men", "life_expectancy_women", "infant_mortality_rate"):
            assert sorted(have) == list(range(1900, end + 1)), c
    for y in years:
        v = lambda c: d.get((c, y))
        assert abs(v("men") + v("women") - v("population")) <= 1000, y
        assert abs(sum(d[(a, y)] for a in AGES) - v("population")) <= 2000, y
        if y < last:
            assert abs(v("births") - v("deaths") - v("natural_increase")) <= 1000, y
            assert abs(v("immigration") - v("emigration") - v("net_migration")) <= 1000, y
            if y >= 1931:  # before that the growth column takes census corrections in one year and the 1 January figures seem to spread them
                assert abs(d[("population", y + 1)] - v("population") - v("population_growth")) <= 1000, y

    exact = {}
    exact.update(table("85722NED", {"births": ("D000128_2", "Totaal levend geboren kinderen", "aantal", 1)}))
    exact.update(table("37979ned", {"deaths": ("M000134_1", "Overledenen", "aantal", 1)}, " and Geslacht eq 'T001038'"))
    ey = sorted({y for _, y in exact})
    assert ey[0] == 1950 and ey == list(range(1950, ey[-1] + 1)) and ey[-1] >= 2025, ey[:2]
    for y in ey:
        for c in ("births", "deaths"):
            if (c, y) in d:
                assert abs(exact[(c, y)] - d[(c, y)]) <= 1000, (c, y)

    write("population.csv", ["year", *MAIN], [[y, *(d.get((c, y)) for c in MAIN)] for y in years])
    write("population-by-age.csv", ["year", "age_group", "population"], [[y, a, d[(a, y)]] for y in years for a in AGES])
    write("births-deaths-exact.csv", ["year", "births", "deaths", "natural_increase"],
          [[y, exact[("births", y)], exact[("deaths", y)], exact[("births", y)] - exact[("deaths", y)]] for y in ey])
    print(f"{len(years)} years {years[0]}-{last}; exact births and deaths {ey[0]}-{ey[-1]}")


if __name__ == "__main__":
    main()
