Is the Northern Hemisphere losing its snow? This dataset gives the area of land covered by snow every month since November 1966, for the Northern Hemisphere as a whole and for Eurasia and North America, measured from satellite images by the Rutgers University Global Snow Lab. It is updated monthly.

## What stands out

- **Early-summer snow has shrunk sharply.** June snow cover averaged 6.5 million km² in 2016-2025, against 11.6 million in 1967-1976: down by more than 40%. The record low was June 2012, at 4.9 million km².
- **Winter snow has not.** January snow cover was about 47 million km² in both periods. The loss is in the melt season: May is down about 15% and June and July by more than 40%.
- **Eurasia has lost the most.** Its June snow cover fell from 5.3 million to 1.9 million km² between the two periods; North America's from 6.4 million to 4.6 million (including Greenland).

## Data

- `data/snow-cover-monthly.csv`: snow-covered land area each month since November 1966, in square kilometres, for the Northern Hemisphere, Eurasia and North America (including Greenland).
- `data/january-june.csv`: Northern Hemisphere snow cover in January and June each year, for comparing winter with the melt season.

Nine months between 1968 and 1971 are missing in the source (July 1968, June-October 1969, July-September 1971).

## Method and caveats

The series comes from weekly charts of snow cover drawn by NOAA analysts from satellite images, which the Rutgers Global Snow Lab converts into monthly areas; it is maintained as a NOAA Climate Data Record. The charts became more detailed in 1999, which affects the early summer months most, when snow is patchy; trends in the melt season are well established, but the size of the early values is less certain. Areas are snow on land only; Greenland's ice sheet counts as snow-covered all year.

## Source and licence

Rutgers University Global Snow Lab, [monthly snow cover extent](https://climate.rutgers.edu/snowcover/) (files `moncov.nhland.txt`, `moncov.eurasia.txt` and `moncov.namgnld.txt`), retrieved 19 December 2026 and archived in `archive/`. Cite as: Robinson, D. A., T. W. Estilow and NOAA CDR Program (2012), NOAA Climate Data Record (CDR) of Northern Hemisphere (NH) Snow Cover Extent (SCE), Version 1, NOAA National Centers for Environmental Information, doi:10.7289/V5N014G9. Rutgers publishes the series freely as a NOAA Climate Data Record without a stated licence; DataHub applies CC BY 4.0 to this compilation.

## Upkeep

Living, updated monthly. A GitHub Action (`.github/workflows/update.yml`) re-downloads the three files on the 6th of each month (`scripts/fetch.sh`), rebuilds the CSVs (`scripts/build.py`) and commits them when they change, after a data check.
