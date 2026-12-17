# Dataset Understanding Test 3

**Sample question:** "Tell me more about [X]."

**Skill version tested:** Ranking-aware workflow. Large collections resolve at collection level.

---

## Live Test (SQLite Database, 2026-12-15)

**[User]** "Tell me more about the CW3E Surface Meteorological Observational Dataset."

**[Skill]**

The [Center for Western Weather and Water Extremes (CW3E) Surface Meteorological Observational Dataset](https://library.ucsd.edu/dc/collection/bb3729724s) contains 12 station-level datasets measuring temperature, relative humidity, pressure, precipitation, and soil moisture at 2-minute intervals across Northern California. Content last updated 2026-12-15; check the Library website for most up to date content.

The stations span 2017 to 2022, with coverage windows varying by site - the earliest stations (Deerwood, Potter Valley North) begin in mid-2017 and the most recent (Seven Oaks Dam) in early 2020, all running through December 2022. A companion dataset, the [Soil Moisture Monitoring Network](https://library.ucsd.edu/dc/object/bb72752427), adds land-atmosphere feedback measurements from 2017 to 2019.

Want me to dive deeper? I can list each station with its coverage dates and direct links, or show what files are in a specific station's dataset.

**[User]** "Yes, list the stations."

**[Skill]**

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
- [Soil Moisture Monitoring Network](https://library.ucsd.edu/dc/object/bb72752427): Jun 2017 - Sep 2019

**[User]** "What variables are in the data and what format are the files in?"

**[Skill]**

Each station measures temperature, relative humidity, pressure, and precipitation at 2-minute intervals; the soil moisture network adds soil moisture at six levels. Each station dataset contains two files: a README text file documenting the station and data, and a ZIP archive of the processed 2-minute data (for example, Boyes Creek Canyon's files are `BCC_README.txt` and `2025-06-09_BCC.zip`).

**[User]** "Is this data publicly available or do I need credentials?"

**[Skill]**

No files in the CW3E collection are flagged as publicly downloadable in the Library's metadata, so access may require a request through the Library or the depositors. Check the [collection page](https://library.ucsd.edu/dc/collection/bb3729724s) to confirm what downloads are currently offered - for comparison, most datasets in UC San Diego Research Data Collections do have publicly downloadable files, so this one may simply need a direct request.

---

**Test notes:** Collection-tier lookup ran in 1.69 ms; object enumeration on follow-up in 0.12 ms; component lookup 0.03 ms. The large-collection rule changed the response shape: the initial answer is now collection-level (name, description, object count, dive-deeper offer) instead of dumping twelve station objects, and station enumeration moved to a follow-up. The collection description is richer than station-level descriptions - it mentions soil moisture at six levels, which only appeared in a single station object's metadata. Public availability answer unchanged from -2: zero files flagged public.
