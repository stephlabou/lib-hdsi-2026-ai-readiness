# Dataset Understanding Test 2

**Sample question:** "Tell me more about [X]."

**Skill version tested:** SQLite database-backed workflow. Dataset questions resolve at object level; component layer answers file/format questions.

---

## Live Test (SQLite Database, 2026-12-15)

**[User]** "Tell me more about the CW3E Surface Meteorological Observational Dataset."

**[Skill]**

The Center for Western Weather and Water Extremes (CW3E) Surface Meteorological Observational Dataset contains twelve station-level datasets measuring conditions at 2-minute intervals across Northern California. Content last updated 2026-12-15; check the Library website for most up to date content.

The stations and coverage periods:

- [Boyes Creek Canyon (BCC)](https://library.ucsd.edu/dc/object/bb98389968): Sep 2017 - Dec 2022
- [Deerwood (DRW)](https://library.ucsd.edu/dc/object/bb17843164): Jun 2017 - Dec 2022
- [Downieville (DLA)](https://library.ucsd.edu/dc/object/bb95318250): Oct 2019 - Dec 2022
- [Feather River College (FRC)](https://library.ucsd.edu/dc/object/bb4002765g): Sep 2019 - Dec 2022
- [Hells Delight (HDC)](https://library.ucsd.edu/dc/object/bb6255344n): Aug 2017 - Dec 2022
- [New Bullards Bar (NBB)](https://library.ucsd.edu/dc/object/bb8507927h): Dec 2019 - Dec 2022
- [North Cow Mountain (NCM)](https://library.ucsd.edu/dc/object/bb0760416v): Sep 2017 - Dec 2022
- [Potter Valley North (PVN)](https://library.ucsd.edu/dc/object/bb3012996d): Jun 2017 - Dec 2022
- [Seven Oaks Dam (SOD)](https://library.ucsd.edu/dc/object/bb2330395v): Feb 2020 - Dec 2022
- [Skyline Harvest (SKY)](https://library.ucsd.edu/dc/object/bb0077816h): Oct 2019 - Dec 2022
- [Windy Gap (WDG)](https://library.ucsd.edu/dc/object/bb4582975m): Sep 2017 - Dec 2022

A related dataset, [Data from: A Soil Moisture Monitoring Network to Assess Controls on Runoff Generation During Atmospheric River Events](https://library.ucsd.edu/dc/object/bb72752427) (Jun 2017 - Sep 2019), is also part of the collection. Each station dataset is described in the collection [Center for Western Weather and Water Extremes (CW3E) Surface Meteorological Observational Dataset](https://library.ucsd.edu/dc/collection/bb3729724s).

**[User]** "What variables are in the data and what format are the files in?"

**[Skill]**

Each station measures temperature, relative humidity, pressure, and precipitation at 2-minute intervals. The station records describe these as processed data products. Each station dataset contains two files: a README text file documenting the station and data, and a ZIP archive of the processed 2-minute data (for example, the Downieville station's files are `DLA_README.txt` and `2025-06-09_DLA.zip`, both served as data-service files from the [Downieville object page](https://library.ucsd.edu/dc/object/bb95318250)).

**[User]** "Is this data publicly available or do I need credentials?"

**[Skill]**

The CW3E station records do not flag any of their files as publicly downloadable in the Library's metadata, so access may require a request through the Library or the depositors. I would treat the object pages as the authoritative check: visit [the CW3E collection](https://library.ucsd.edu/dc/collection/bb3729724s) and confirm the download buttons are available. For comparison, 17,282 of the 25,472 datasets in UC San Diego Research Data Collections do have publicly downloadable files, so availability varies by dataset and this one may simply need a direct request.

---

**Test notes:** Collection-scoped object query ran in 20.9 ms across 12 rows; component lookup in 0.04 ms. The key behavioral change: "tell me more about CW3E" previously returned one collection record; the object-level workflow returns twelve station datasets with per-station coverage dates, which is more granular but requires the skill to aggregate rather than summarize one record. File-format questions that previously required opening raw CSVs at query time are now single indexed lookups. The public availability answer changed materially: the previous response said RDCP items are publicly accessible; the component-level flag data shows CW3E files are not flagged public, so the response now says so and defers to the object page.
