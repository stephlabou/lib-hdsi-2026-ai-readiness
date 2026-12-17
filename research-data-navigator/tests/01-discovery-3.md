# Discovery Test 3

**Sample question:** "Is there data related to climate change in California?"

**Skill version tested:** Ranking-aware workflow: two-tier DAMS search (collections then objects), data-likeness prioritization, component threshold, A-Z tag priority.

---

## Live Test (SQLite Database, 2026-12-15)

**[User]** "Is there data related to climate change in California?"

**[Skill]**

UC San Diego researchers hold several datasets related to climate change in California, spanning extreme precipitation and storms, wildfire risk, ocean and coastal conditions, and air quality. Content last updated 2026-12-15; check the Library website for most up to date content.

**UC San Diego Research Data Collections:**

- [Historical Catalog of Winter Weather Regimes Impacting California, 1949-2017](https://library.ucsd.edu/dc/object/bb70405169)
  A six-decade catalog of winter weather regimes affecting California, relevant to historical storm and precipitation patterns.

- [Wildfire Data Analysis: Predicting Risk and Severity in San Diego County](https://library.ucsd.edu/dc/object/bb3077072p) and [Wildfire Smoke Detection Analysis](https://library.ucsd.edu/dc/object/bb8815458t)
  Two San Diego County wildfire analysis datasets covering risk, severity, and smoke detection.

- [Data from: Toward probabilistic post-fire debris-flow hazard decision support](https://library.ucsd.edu/dc/object/bb26726125)
  Post-fire debris-flow hazard modeling, relevant to fire-flood cascades in California landscapes.

- [Radiosonde Data Collected During California Storms](https://library.ucsd.edu/dc/object/bb60495334)
  Upper-air measurements capturing atmospheric structure during California storm events.

- [Southern California Narrow Cold-Frontal Rainband (NCFR) Catalogue (1995-2020)](https://library.ucsd.edu/dc/object/bb84390011)
  A 26-year catalogue of an intense precipitation storm type.

- [Data from: Ocean Surface Salinity Response to Atmospheric River Precipitation](https://library.ucsd.edu/dc/object/bb6049139f)
  Coastal ocean responses to atmospheric rivers, connecting extreme precipitation to ocean conditions.

- [ISDE ROMS Hindcast model simulations](https://library.ucsd.edu/dc/object/bb79274781) (from [Observations and Model Simulations from the Inner-Shelf Dynamics Experiment (ISDE)](https://library.ucsd.edu/dc/collection/bb7172902v))
  Regional ocean model hindcast simulations for the California inner shelf, relevant to coastal ocean dynamics.

- [Carbonaceous Aerosol Particle Measurements from Cal-Mex 2010 in Tijuana, Mexico](https://library.ucsd.edu/dc/object/bb06161356) and the [XRF and FTIR data from Pismo Beach Air Quality Study](https://library.ucsd.edu/dc/object/bb29105156)
  Two Southern and Central California air quality measurement datasets.

**A-Z Databases:** [Earth, Atmospheric & Aquatic Science Collection](https://go.openathens.net/redirector/ucsd.edu?url=https%3A%2F%2Fsearch.proquest.com%2Fearthatmosphericaquatic%2Fadvanced%3Faccountid%3D14524), [Meteorological & Geoastrophysical Abstracts](https://go.openathens.net/redirector/ucsd.edu?url=https%3A%2F%2Fsearch.proquest.com%2Fmga%2Fadvanced%3Faccountid%3D14524), [Environment Complete](https://research.ebsco.com/c/xuxb7f/search/advanced/filters?db=eih) (all licensed resources, SSO).

**The Library's guide to Data & Statistics sources** links to [NOAA Climate Data Online](https://www.ncdc.noaa.gov/cdo-web/), [EPA Climate Change Indicators](https://www.epa.gov/climate-indicators), and [data.gov climate resources](https://www.data.gov/climate/) in its [Climate Data & Statistics](https://ucsd.libguides.com/data-statistics/climate) section.

**[User]** "Which of these are open access?"

**[Skill]**

Checking the download flags on the datasets listed: the storm catalogues, radiosonde data, NCFR catalogue, and salinity datasets have publicly downloadable files, so you can get the data directly from their object pages. The wildfire analysis and air quality datasets vary by file; their object pages show which files are directly downloadable. The A-Z databases require UCSD SSO, and the LibGuides links are open government portals.

---

**Test notes:** Collection tier ran at 0.07-1.76 ms per query across six semantic expansions; object tier at 0.16-0.47 ms with data filtering. Changes from the -2 run: the Green New Deal document objects (meeting slides, coalition principles, rally photos) are fully excluded by the data-likeness filter - previously five of them occupied result slots. Two new resources surfaced: ISDE ROMS Hindcast Model Simulations and the Cal-Mex aerosol dataset, both data-heavy objects that FTS ranked lower than documents before the score-ordering was added. The collection tier surfaced "Data from: X" single-object collections, which resolve identically at object level since the collection is the dataset.
