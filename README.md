The Northern Hemisphere has lost more than 40% of its June snow since the late 1960s, and none of its January snow. This dataset gives the area of land covered by snow every month since November 1966, for the Northern Hemisphere as a whole and for Eurasia and North America, measured from satellite images by the Rutgers University Global Snow Lab. It is updated monthly.

## What stands out

- **Early-summer snow has shrunk sharply.** June snow cover averaged 6.5 million km² in 2016-2025, against 11.6 million in 1967-1976: down by more than 40%. The record low was June 2012, at 4.9 million km².
- **Winter snow has not.** January snow cover was about 47 million km² in both periods. The loss is in the melt season: May is down about 15% and June and July by more than 40%.
- **Eurasia has lost the most.** Its June snow cover fell from 5.3 million to 1.9 million km² between the two periods; North America's from 6.4 million to 4.6 million including Greenland, or from 4.3 million to 2.5 million without it.

## Data

- `data/snow-cover-monthly.csv`: snow-covered land area each month since November 1966, in square kilometres, for the Northern Hemisphere, Eurasia and North America (including Greenland).
- `data/january-june.csv`: Northern Hemisphere snow cover in January and June each year, for comparing winter with the melt season.

Nine months between 1968 and 1971 are missing in the source (July 1968, June-October 1969, July-September 1971).

## Method and caveats

The series comes from weekly charts of snow cover drawn by NOAA analysts from satellite images until 1999, and since then from NOAA's daily snow product, which the Rutgers Global Snow Lab converts into weekly and monthly areas; it is maintained as a NOAA Climate Data Record. June declines in this record are steeper than in other snow datasets, and early charts overstated summer snow in parts of the Arctic, so the direction of the spring and summer decline is well established but its exact size is less certain. Areas are snow on land only. Greenland counts as almost entirely snow-covered, about 2.1 million km², in nearly every month, which softens the summer declines for North America and the hemisphere: without Greenland, the hemisphere's June snow cover fell by about 54%.

## Source and licence

Rutgers University Global Snow Lab, [monthly snow cover extent](https://climate.rutgers.edu/snowcover/) (files `moncov.nhland.txt`, `moncov.eurasia.txt` and `moncov.namgnld.txt`), retrieved 19 December 2026 and archived in `archive/`. Cite as: Robinson, D. A., T. W. Estilow and NOAA CDR Program (2012), NOAA Climate Data Record (CDR) of Northern Hemisphere (NH) Snow Cover Extent (SCE), Version 1, NOAA National Centers for Environmental Information, doi:10.7289/V5N014G9. Rutgers publishes the series freely as a NOAA Climate Data Record without a stated licence; DataHub applies CC BY 4.0 to this compilation.

## Upkeep

Living, updated monthly. A GitHub Action (`.github/workflows/update.yml`) re-downloads the three files on the 6th of each month (`scripts/fetch.sh`), rebuilds the CSVs (`scripts/build.py`) and commits them when they change, after a data check.
