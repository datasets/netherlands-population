In 2022 deaths passed births in the Netherlands for the first time since at least 1900, and they have stayed ahead every year since. In 2025, 173,000 people died and 167,000 were born. The population still passed 18 million, because far more people moved in than left. This dataset has the figures for every year since 1900.

## What stands out

- **All the growth since 2022 has come from migration.** Between January 2022 and January 2026 the country gained 540,000 people, while deaths outnumbered births by 21,000. In 2020 it had been almost a dead heat: in the final figures births were ahead by three.
- **More babies were born in 1946 than in any other year**: 284,000, in a country of 9 million. In 2025, with twice as many people, there were 167,000. Women now have 1.4 children on average, the lowest figure in the series.
- **Deaths jumped to 141,000 in 1945**, nearly double the number before the war. Hunger and hardship killed about 16,000 in the western provinces that year.
- **One person in five is now 65 or older**, against one in 17 in 1900. The number aged 80 and over has gone from 35,000 to nearly a million.

## Data

- `population.csv`: one row per year from 1900. Population is on 1 January; births, deaths and migration cover the whole year. Also birth and death rates, children per woman, infant mortality and, from 1950, life expectancy.
- `population-by-age.csv`: population in five age groups on 1 January.
- `births-deaths-exact.csv`: exact births and deaths since 1950.

The latest year has only a population figure.

## Caveats

- **Jews murdered after deportation are not in the deaths.** About 104,000 are counted as emigrants, because they were taken off the population registers when they were deported. So are 39,000 others who died abroad: political prisoners, forced labourers and soldiers in German service. [Statistics Netherlands explains why](https://www.cbs.nl/nl-nl/achtergrond/2008/02/210-duizend-oorlogsslachtoffers) (in Dutch).
- **Figures are rounded to the nearest thousand** except in `births-deaths-exact.csv`, so sums can be out by one or two thousand.
- **Emigration includes people who left without telling anyone** and were later taken off the registers; `emigration_reported` leaves them out. The rules for who counts as a migrant changed in 1994, and the handling of corrections in 2010.
- **Before 1931, population change and the growth column do not match**, by up to 77,000 in a year. The growth column takes the corrections from the 1909, 1920 and 1930 censuses in a single year, while the 1 January figures appear to spread them over earlier years. Over each decade the two agree.
- **Only people on a municipal register are counted**, so not those living in the country illegally, diplomats or NATO personnel.

## Source and licence

Statistics Netherlands (CBS), open data tables [85524NED](https://datasets.cbs.nl/odata/v1/CBS/85524NED) (population from 1899), [85722NED](https://datasets.cbs.nl/odata/v1/CBS/85722NED) (births) and [37979ned](https://datasets.cbs.nl/odata/v1/CBS/37979ned) (deaths). Licensed under [Creative Commons Attribution 4.0](https://www.cbs.nl/en-gb/about-us/website/copyright): credit Statistics Netherlands. DataHub translated the column names and turned thousands into whole numbers.

## Upkeep

Updated annually. Statistics Netherlands adds each year's final figures between July and September; a job checks every month and publishes if the data check passes. Provisional figures come out earlier but are not included. Figures above are from the September 2026 release.
