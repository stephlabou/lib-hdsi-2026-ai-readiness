# Discovery Test 4 (07): Earthquakes

**Sample question framing:** "Is there data about X?"

**Domain:** Seismology / geophysics. **Skill version tested:** Corrected structure (no Public Source Download reliance), two-tier search with data-share collection filter.

---

## Live Test (SQLite Database, 2026-12-16)

**[User]** "Is there data about earthquakes in Southern California?"

**[Skill]**

Yes - UC San Diego holds cruise-collected seismic data from Scripps Institution of Oceanography research expeditions, though the holdings skew toward offshore and Pacific surveys rather than on-land Southern California networks. Content last updated 2026-12-15; check the Library website for most up to date content.

**UC San Diego Research Data Collections:**

The main holding is the [Data from Scripps Research Expeditions 1953-2005 collection](https://library.ucsd.edu/dc/collection/bb29737300), which contains 1,514 datasets from research vessel expeditions, many involving seismic surveying, seafloor mapping, and instrument deployments. I can list the specific expeditions that collected seismic data if you want to dive deeper.

**A-Z Databases:** [Earthquake Engineering Abstracts](https://go.openathens.net/redirector/ucsd.edu?url=https%3A%2F%2Fwww.proquest.com%2Fearthquake%2Fadvanced%2F%3Faccountid%3D14524) (licensed resource, SSO) indexes earthquake engineering literature; it is a literature index, not a data archive.

**The Library's guide to Data & Statistics sources** links to the [USGS Earthquake Catalog](https://earthquake.usgs.gov/earthquakes/search/), the best free source for Southern California earthquake event data.

**[User]** "Yes, list the seismic expeditions."

**[Skill]**

- [Panorama Expedition Leg 07 - Cruise Data](https://library.ucsd.edu/dc/object/bb8196367c): deployment and recovery of downhole and seafloor broadband seismic instruments.
- [Westward Expedition Leg 0 - Cruise Data](https://library.ucsd.edu/dc/object/bb12338636): SeaBeam, 3.5 kHz seismic, and gravity instrument tests off San Diego.
- [Avon Expedition Leg 09 - Cruise Data](https://library.ucsd.edu/dc/object/bb4168997z): Holocene seismic events studied via coring and bathymetry.
- [Alarcon Expedition Leg 02 - Cruise Data](https://library.ucsd.edu/dc/object/bb3076831d): Alarcon Seamount study including rock dredging and heat flow.
- [NEMO03MV New Millenium Of Oceanography Expedition Leg 03 - Cruise Data](https://library.ucsd.edu/dc/object/bb00051669): seismic surveying of proposed ocean drilling sites with Seabeam mapping.
- [Tera Expedition Leg 01 - Cruise Data](https://library.ucsd.edu/dc/object/bb9322665c): a two-ship multichannel seismic field program producing detailed imaging.

For on-land Southern California earthquake catalogs and waveform data, the [USGS Earthquake Catalog](https://earthquake.usgs.gov/earthquakes/search/) remains the strongest source - the Library's cruise data complements rather than replaces it.

---

**Test notes:** Collection tier matched the expedition collection (1,514 objects, data_share 0.5046 - just above the 0.5 filter, a borderline pass worth flagging). Object tier returned the six seismic cruise legs at 0.1-0.2 ms, all data-classified with high scores. The collection was new territory for the tests: it is the largest multi-purpose collection surfaced so far and resolves at collection level. The collection's ARK (bb29737300) is distinct from the dangling reference (bb4404992g) previously found in the object volumes - that unresolved reference remains a separate data gap.
