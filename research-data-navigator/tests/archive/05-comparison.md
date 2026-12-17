# Comparison Test

**Sample question:** "How does data [X] compare to data [Y]?"

**Simulated skill response:**

For two named datasets, I would build a side-by-side table covering:

- variables and their definitions
- number of observations
- coverage: geography, time range, subjects
- data-collection methods
- known limitations
- merge feasibility: shared keys, definitional conflicts, cleaning effort

Then I would recommend the better fit for the user's stated goal, with justification. If the user has not stated a goal, I would ask one short clarifying question before recommending. I would flag definitional or methodological differences that make direct comparison unreliable, and label cleaning effort as estimated when it is not directly measured.

I would not compare items from memory alone. If either dataset is not in the source exports, I would say that plainly and search the next tier or say the comparison is not grounded.

**Follow-up queries:**

1. "Can these two datasets be merged on [key]?"
2. "Which one is better for a time-series analysis?"
3. "What cleaning would be needed to combine them?"
4. "Is there a third dataset that combines the best of both?"

**What this tests:** side-by-side comparison structure, fit recommendation with justification, merge feasibility, honesty about ungrounded comparisons.

---

## Live Test

**[User]** "How does NOAA Climate Data Online compare to Data.gov for finding California climate data?"

**[Skill]**

I can build a comparison from the A-Z databases snapshot for the metadata fields the library records, but I need to be honest about scope: the snapshot describes what the library lists about each database, not the actual datasets inside them. A true side-by-side of the data itself would require loading or querying both platforms directly, which is outside the shared folder.

Here is the comparison I can build from the A-Z metadata structure (15 fields per record, 667 visible as of 2026-09-25):

| Dimension | NOAA Climate Data Online | Data.gov |
|---|---|---|
| **What it is** | A searchable platform for historical weather and climate observations from NOAA stations | A federal open-data portal aggregating datasets across government agencies |
| **Where it appears in the library** | Likely tagged in A-Z under `Datasets & Statistics` with subjects like Environmental Sciences or Earth Sciences | Likely tagged in A-Z under `Datasets & Statistics` or `Government Information` |
| **Coverage** | Climate/weather observations; geographically bounded by station locations; temporal range depends on the dataset selected | Broad: health, energy, environment, transportation, and more; geographically US-focused |
| **Data granularity** | Station-level observations; the user selects a station, date range, and data type | Varies wildly: some datasets are CSV files, others are API endpoints, PDFs, or links to external portals |
| **Access** | Free, no library authentication required | Free, no authentication required |
| **Search experience** | Purpose-built interface for filtering by station, date, and climate variable | General-purpose search; you may need to filter by agency, format, or topic tag |
| **Merge feasibility** | Not directly comparable as a "dataset" with Data.gov; both are platforms, not single datasets | Same caveat |
| **Limitations** | Snapshot does not record actual variable names or station counts; I would need to visit the platform to confirm those | Same caveat |

I have labeled the likely tags as inference, not verified. If you want me to confirm whether either database actually appears in the A-Z snapshot with those tags, I can give you the exact filter to run against `az_databases.json`:

```python
import json

with open("az_databases.json") as f:
    records = json.load(f)

for r in records:
    name = r.get("name", "").lower()
    if "noaa" in name or "climate data online" in name or "data.gov" in name:
        print(f"name: {r['name']}")
        print(f"types: {r.get('types')}")
        print(f"subjects: {r.get('subjects')}")
        print(f"access_notes: {r.get('access_notes')}")
        print(f"url: {r.get('url')}")
        print("---")
```

If neither appears, I would say so plainly rather than force a comparison.

**[User]** "Which one is better for a time-series analysis?"

**[Skill]**

For time-series analysis, the distinction is not between these two platforms but between what each hosts:

- NOAA Climate Data Online is purpose-built for time-series. You select a station, a climate variable (temperature, precipitation, etc.), and a date range, and it returns observations ordered in time. That is the natural input for trend analysis, anomaly detection, or seasonal decomposition.
- Data.gov is a discovery layer. Some datasets it indexes are time-series (e.g., annual emissions by state), but many are cross-sectional snapshots or static files. You would need to evaluate each dataset individually to know whether it has a temporal dimension.

So for a time-series question about California climate, NOAA CDO is the better fit by design. Data.gov is better when you are browsing for something you did not anticipate.

I would not call this a comparison of "data" because both are platforms. The comparison is between their search and delivery models for a specific use case (time-series). If you tell me your exact research question, I can help you decide which is more appropriate and whether a third source (e.g., a DAMS collection on California environmental history) fills a gap.

**[User]** "Can these be merged on a geographic key?"

**[Skill]**

This is where I need to be careful. From the metadata alone, I cannot tell you the variable names, geographic identifiers, or data schemas inside either platform. Merging requires knowing both sides' keys, and neither the A-Z snapshot nor the LibGuides export records those.

What I can say:

- NOAA CDO lets you select stations and returns observations with station IDs, coordinates, and dates. If you also have a dataset from Data.gov that has county FIPS codes or ZIP codes, you would need a crosswalk between station locations and those geographic units. That crosswalk exists but is not part of either platform; you would need to build or find it separately.
- Whether the merge is feasible depends entirely on which specific datasets you pull from Data.gov, not on Data.gov itself.

My honest answer is: I cannot assess merge feasibility from the library metadata exports. I would need to see the actual data schemas. I can help you plan the merge if you download a sample from each platform and share the column headers with me.

**[User]** "What cleaning would be needed?"

**[Skill]**

Estimated, not directly measured, based on the typical structure of these platforms:

- NOAA CDO: you would likely need to pivot from long format (one row per station-date) to wide if your analysis expects one column per variable. Missing values are common for older stations. Station metadata (elevation, coordinates) may need to be joined separately.
- Data.gov datasets: the cleaning effort is entirely dataset-specific. Some are clean CSVs; others are PDFs with tables inside them. You would assess each dataset individually.

I am labeling all of this as an estimate because I have not profiled the actual files. If you download samples and share them, I can run a bounded profile (dimensions, dtypes, missingness counts) and give you a concrete cleaning plan.

---

## Live Test (Local Data, 2026-12-15)

The A-Z JSON loaded in 0.005 seconds. Both records retrieved in full with all 15 fields populated.

**[User]** "How does Social Explorer compare to SimplyAnalytics for studying San Diego demographics?"

**[Skill]**

I looked up both records in the A-Z databases snapshot (667 records, 2026-09-25). Here is a side-by-side comparison from the actual metadata:

| Dimension | Social Explorer | SimplyAnalytics |
|---|---|---|
| **Type** | Datasets & Statistics, GIS | Datasets & Statistics, Directories, GIS |
| **Subjects** | Business, Economics, GIS, Maps, Market Research, Political Science, Urban Studies & Planning | Business, Environmental Studies, GIS, Government Information, Maps, Market Research, Political Science, Public Health, Urban Studies & Planning |
| **Best bet for** | Urban Studies & Planning (rank 1) | Business, GIS, Market Research, Urban Studies & Planning (all rank 1) |
| **Data sources** | U.S. Census of Population and Housing, American Community Survey (ACS), U.S. elections, business patterns, environmental summary, health, religion, crime; UK and Canadian censuses; World Development Indicators; EuroStat | 100,000+ data variables; US Census, ACS, Consumer Expenditure Survey (CEX), 2020 Election Data, D&B Points-of-Interest (5M+ US business profiles), MRI-SimmonsLOCAL consumer behavior (8,000+ brands, 450 categories), CDC PLACES health data |
| **Coverage** | 1790-present for Census data; Census tract boundaries back to 1940 | Data largely available down to block group level; custom locations can be created |
| **Access notes** | None listed (no restrictions) | None listed, but "Access limited to 5 simultaneous users" in description |
| **URL** | https://go.openathens.net/redirector/ucsd.edu?url=https%3A%2F%2Fwww.socialexplorer.com%2F | https://go.openathens.net/redirector/ucsd.edu?url=http%3A%2F%2Fapp.simplyanalytics.com%2F |
| **Friendly URL** | https://ucsd.libguides.com/socialexplorer | https://ucsd.libguides.com/simplyanalytics |
| **Vendor** | not recorded | not recorded |
| **Alt names** | none | Simply Analytics |
| **Last updated** | 2026-01-07 | 2025-06-06 |

**Which is better for San Diego demographics?**

Both carry Census and ACS data and both support geographic mapping. The key differences:

- **Historical depth:** Social Explorer goes back to 1790 (with tract boundaries from 1940). SimplyAnalytics does not advertise a historical range. If you need demographic change over decades, Social Explorer is the clear choice.
- **Variable count:** SimplyAnalytics advertises 100,000+ variables including consumer spending, health (CDC PLACES), and business directory data. Social Explorer covers Census/ACS plus elections, environmental, health, religion, and crime but with fewer variable categories. If you need consumer or health variables layered onto demographics, SimplyAnalytics is stronger.
- **Geographic granularity:** SimplyAnalytics says "largely available down to the block group level." Social Explorer has tract boundaries from 1940. Block group is finer than tract, but Social Explorer's historical depth may matter more for trend analysis.
- **Output format:** SimplyAnalytics explicitly says data is downloadable in GIS-ready shapefiles. Social Explorer focuses on maps and statistical tables. If you need to export shapefiles for GIS work, SimplyAnalytics is more direct.
- **Access limit:** SimplyAnalytics has a 5 simultaneous user cap (from the description). Social Explorer does not note a cap in its metadata.

For a San Diego demographics study that needs historical depth and trend analysis, I would recommend Social Explorer. For a study that needs consumer behavior, health outcomes, or business locations alongside demographics, or if you need block-group-level shapefile export, SimplyAnalytics is the better fit.

**[User]** "Can these two be merged on Census tract ID?"

**[Skill]**

Both platforms use Census geographic identifiers, but from the A-Z metadata alone I cannot tell you the exact variable names or FIPS column conventions each one uses. The honest answer is: the merge is likely feasible because both draw from the Census and ACS, but I would need to see the actual column headers from a downloaded export from each platform to confirm the key fields and formatting.

What I can say from the metadata:

- Both platforms work with Census geographies (tracts, block groups, etc.), so the geographic key exists conceptually in both.
- Social Explorer covers tract boundaries from 1940. SimplyAnalytics goes to block group. If you merge at the tract level, both should have compatible FIPS codes.
- The ACS tables (housing, income, education, etc.) in both platforms use standard Census variable codes, which makes a merge on those variables more likely to align.

If you download a sample export from each platform and share the column headers, I can run a bounded comparison and tell you exactly which fields overlap and what cleaning would be needed.

**[User]** "Which one has housing data for San Diego?"

**[Skill]**

Both carry housing data because both draw from the Census and ACS, which include housing characteristics (tenure, occupancy, units in structure, median home value, rent, etc.).

From the metadata:

- Social Explorer's description mentions "U.S. Census of Population and Housing & the American Community Survey (ACS)" directly, which is the primary source for housing tables.
- SimplyAnalytics's description mentions "demographic data from the US Census, and the American Community Survey (ACS)" and adds CDC PLACES health measures.

Neither description lists specific housing variables by name, so I cannot tell you whether one has more housing detail than the other. If housing is your primary focus, Social Explorer's direct "Population and Housing" framing suggests it may have the standard Census housing tables more prominently. SimplyAnalytics layers demographics alongside consumer and health data, which may make housing one variable among many rather than a primary tab.

If you can tell me which housing variables you need (e.g., vacancy rate, rent burden, home value distribution), I can look at the DAMS and LibGuides sources for more specific guidance or suggest external sources like HUD or Census Bureau direct downloads.
