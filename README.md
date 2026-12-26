The US Strategic Petroleum Reserve, the federal government's emergency stock of crude oil in salt caverns on the Gulf Coast, fell to about 260 million barrels in December 2026. That is its lowest level since 1982 and just over a third of its peak of 727 million barrels at the start of 2010. This dataset gives the reserve's stocks every week since 1982, alongside commercial crude oil stocks, and every month since October 1977, three months after the first oil arrived, from the US Energy Information Administration.

## What stands out

- **The reserve lost more than 150 million barrels between March and December 2026**, falling from 415 million to about 260 million in nine months, more than a third of what it held.
- **It is now below its low after the 2022 release**, which took it from 593 million barrels in January 2022 to 347 million in July 2023; it was then partly refilled to 415 million.
- **Commercial stocks have held more crude than the reserve since September 2022**: about 420 million barrels against 260 million in mid-December 2026. In 2010 the reserve held more than twice as much as commercial stocks.

## Data

- `data/spr-weekly.csv`: one row per week from 20 August 1982, in thousand barrels: crude oil in the Strategic Petroleum Reserve, commercial crude oil stocks (everything outside the reserve), and the two together. Some weeks in 1982 and 1983 are missing in the source.
- `data/spr-monthly.csv`: one row per month from October 1977, in thousand barrels: crude oil in the reserve at the end of the month. EIA publishes monthly figures about three months after the weekly ones.

## Source and licence

US Energy Information Administration, Petroleum and Other Liquids: [weekly stocks of crude oil in the SPR](https://www.eia.gov/dnav/pet/hist/LeafHandler.ashx?n=PET&s=WCSSTUS1&f=W) (series WCSSTUS1), [weekly stocks excluding the SPR](https://www.eia.gov/dnav/pet/hist/LeafHandler.ashx?n=PET&s=WCESTUS1&f=W) (WCESTUS1) and [monthly stocks in the SPR](https://www.eia.gov/dnav/pet/hist/LeafHandler.ashx?n=PET&s=MCSSTUS1&f=M) (MCSSTUS1). Source: U.S. Energy Information Administration (Dec 2026). EIA's [copyright and reuse page](https://www.eia.gov/about/copyrights_reuse.php) says its data are in the public domain and may be used and distributed freely, with an acknowledgment that includes the publication date.

## Upkeep

Updated weekly. EIA publishes the weekly stocks each Wednesday; a GitHub Actions job runs every Thursday, rebuilds both files with `python3 scripts/build.py` (it needs xlrd), runs a data check (no empty, shrunken or reshaped files, no lost weeks) and commits to the main branch if it passes. The figures quoted above are for mid-December 2026.
