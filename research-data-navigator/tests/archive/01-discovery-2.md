# Discovery Test 2

**Sample question:** "Is there data related to climate change in California?"

**Skill version tested:** SQLite database-backed workflow (dams_objects FTS + component layer). DAMS results surface at object level with collection context.

---

## Live Test (SQLite Database, 2026-12-15)

**[User]** "Is there data related to climate change in California?"

**[Skill]**

UC San Diego researchers hold several datasets related to climate change in California, spanning wildfire risk, extreme precipitation and storms, ocean and coastal conditions, and air quality. Content last updated 2026-12-15; check the Library website for most up to date content.

**UC San Diego Research Data Collections:**

- [Historical Catalog of Winter Weather Regimes Impacting California, 1949-2017](https://library.ucsd.edu/dc/object/bb70405169) (collection: [Historical Catalog of Winter Weather Regimes Impacting California, 1949-2017](https://library.ucsd.edu/dc/collection/bb3525124r))
  A catalog of winter weather regimes affecting California over six decades, relevant to understanding historical storm and precipitation patterns.

- [Wildfire Data Analysis: Predicting Risk and Severity in San Diego County](https://library.ucsd.edu/dc/object/bb3077072p) (collection: [Data Science & Engineering Master of Advanced Study (DSE MAS) Capstone Projects](https://library.ucsd.edu/dc/collection/bb8093534p))
  Analysis of wildfire risk and severity prediction for San Diego County, directly relevant to California fire regimes under climate change.

- [Data from: Toward probabilistic post-fire debris-flow hazard decision support](https://library.ucsd.edu/dc/object/bb26726125)
  Post-fire debris-flow hazard modeling data, relevant to the cascade of fire and flood risks in California landscapes.

- [Radiosonde Data Collected During California Storms](https://library.ucsd.edu/dc/object/bb60495334)
  Upper-air balloon measurements from California storm events, capturing atmospheric structure during heavy precipitation.

- [Southern California Narrow Cold-Frontal Rainband (NCFR) Catalogue (1995-2020)](https://library.ucsd.edu/dc/object/bb84390011)
  A 26-year catalogue of narrow cold-frontal rainbands, a storm type associated with intense precipitation and flooding in Southern California.

- [Data from: Ocean Surface Salinity Response to Atmospheric River Precipitation](https://library.ucsd.edu/dc/object/bb6049139f)
  Ocean salinity responses to atmospheric river events, connecting extreme precipitation to coastal ocean conditions.

- [XRF and FTIR data from Pismo Beach Air Quality Study from May 2019 - May 2021](https://library.ucsd.edu/dc/object/bb29105156)
  Aerosol composition measurements from a Central California coastal site, relevant to air quality and transported pollution.

- [An annotated checklist of the bees (Hymenoptera: Anthophila) of San Diego County, California](https://library.ucsd.edu/dc/object/bb8534049c)
  Species distribution records for San Diego County bees, relevant to biodiversity and pollinator responses to environmental change.

**A-Z Databases:**

- [Earth, Atmospheric & Aquatic Science Collection](https://go.openathens.net/redirector/ucsd.edu?url=https%3A%2F%2Fsearch.proquest.com%2Fearthatmosphericaquatic%2Fadvanced%3Faccountid%3D14524) (licensed resource, SSO)
- [Meteorological & Geoastrophysical Abstracts (MGA)](https://go.openathens.net/redirector/ucsd.edu?url=https%3A%2F%2Fsearch.proquest.com%2Fmga%2Fadvanced%3Faccountid%3D14524) (licensed resource, SSO)
- [Environment Complete](https://research.ebsco.com/c/xuxb7f/search/advanced/filters?db=eih) (licensed resource, SSO)

**The Library's guide to Data & Statistics sources** has a [Climate Data & Statistics](https://ucsd.libguides.com/data-statistics/climate) section linking to [NOAA Climate Data Online](https://www.ncdc.noaa.gov/cdo-web/), [EPA Climate Change Indicators](https://www.epa.gov/climate-indicators), and [data.gov climate resources](https://www.data.gov/climate/), plus a [San Diego & California](https://ucsd.libguides.com/data-statistics/sandiego) section.

**[User]** "Which of these are open access?"

**[Skill]**

For the Research Data Collections items, the metadata records whether each dataset has publicly downloadable files: 7 of the 8 listed above have at least one publicly downloadable file in their records. The wildfire and debris-flow modeling items are student research project deposits; their individual files may have different availability, so check the object pages for specifics. The A-Z databases require UCSD single sign on (SSO), and the LibGuides links point to open government data portals with no login required.

---

**Test notes:** DAMS search ran at 0.08-0.18 ms per query across ten semantic expansions; A-Z at 1.72 ms; LibGuides at 0.23 ms. Object-level search surfaced eight new specific datasets (wildfire risk, storm catalogues, radiosondes) that the collection-level index did not surface as individual results. The CW3E collection, a top hit in the collection-level version, no longer surfaces as a single result because it fragments into station-level objects that rank below these more topically specific datasets. A-Z results now include Meteorological & Geoastrophysical Abstracts, previously absent.
