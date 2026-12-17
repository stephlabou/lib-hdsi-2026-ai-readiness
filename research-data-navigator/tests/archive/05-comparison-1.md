# Comparison Test 1

**Sample question:** "How does [X] compare to [Y]?"

**Skill version tested:** Updated SKILL.md with user-facing framing, link formatting, and SSO labeling rules.

---

## Live Test (Updated Skill, Local Data, 2026-12-15)

**[User]** "How does Social Explorer compare to SimplyAnalytics for studying San Diego demographics?"

**[Skill]**

Both are library-licensed statistical data sources with mapping capabilities. Content last updated 2026-09-25; check the Library website for most up to date content.

| Dimension | [Social Explorer](https://ucsd.libguides.com/socialexplorer) (licensed resource, SSO) | [SimplyAnalytics](https://ucsd.libguides.com/simplyanalytics) (licensed resource, SSO) |
|---|---|---|
| **Best bet for** | Urban Studies & Planning | Business, GIS, Market Research, Urban Studies & Planning |
| **Data sources** | US Census of Population and Housing, American Community Survey (ACS), US elections, business patterns, environmental summary, health, religion, crime; UK and Canadian censuses; World Development Indicators; EuroStat | 100,000+ data variables including US Census, ACS, Consumer Expenditure Survey, 2020 Election Data, D&B Points-of-Interest (5M+ US business profiles), MRI-SimmonsLOCAL consumer behavior (8,000+ brands), CDC PLACES health data |
| **Historical range** | 1790-present; Census tract boundaries from 1940 | Current data; no historical range advertised |
| **Geographic granularity** | Census tract level | Block group level; custom locations can be created |
| **Output format** | Maps and statistical tables | GIS-ready shapefiles, maps, and reports |
| **Access limit** | No limit noted | Limited to 5 simultaneous users |
| **Subjects** | Business, Economics, GIS, Maps, Market Research, Political Science, Urban Studies & Planning | Business, Environmental Studies, GIS, Government Information, Maps, Market Research, Political Science, Public Health, Urban Studies & Planning |

**Which is better for San Diego demographics?**

- If you need **historical depth** (demographic change over decades), Social Explorer is the clear choice with Census data back to 1790 and tract boundaries from 1940.
- If you need **variable richness** (consumer spending, health outcomes, business locations alongside demographics), SimplyAnalytics is stronger with 100,000+ variables.
- If you need **fine-grained geography**, SimplyAnalytics goes to block group (finer than tract) and lets you create custom boundaries.
- If you need **GIS export**, SimplyAnalytics explicitly provides downloadable shapefiles.
- If you need **reliable access**, Social Explorer has no simultaneous-user cap while SimplyAnalytics is limited to 5.

**[User]** "Which one has housing data for San Diego?"

**[Skill]**

Both carry housing data because both draw from the Census and ACS, which include housing characteristics (tenure, occupancy, units in structure, median home value, rent, etc.).

Social Explorer's description directly mentions "Population and Housing" as its core data, suggesting housing tables are a primary feature. SimplyAnalytics layers demographics alongside consumer and health data, so housing is one variable category among many.

Neither description lists specific housing variables by name. If housing is your primary focus, Social Explorer's direct framing suggests it may have the standard Census housing tables more prominently.

**[User]** "Can these two be merged on Census tract ID?"

**[Skill]**

Both platforms use Census geographic identifiers, but from the metadata alone I cannot tell you the exact variable names or FIPS column conventions each one uses. The merge is likely feasible because both draw from the Census and ACS, but I would need to see the actual column headers from a downloaded export from each platform to confirm.

What I can say from the metadata:

- Both work with Census geographies (tracts, block groups).
- Social Explorer covers tract boundaries from 1940. SimplyAnalytics goes to block group. If you merge at the tract level, both should have compatible FIPS codes.
- The ACS tables in both platforms use standard Census variable codes.

If you download a sample export from each and share the column headers, I can run a comparison and tell you what cleaning would be needed.
