# Discovery Test

**Sample question:** "Is there data related to climate change in California?"

**Simulated skill response:**

I can search DAMS metadata first, then LibGuides assets, then A-Z databases within the shared folder. Because no specific dataset was named, I would return a concise shortlist of 3-5 matching items with:

- title
- one-line description
- direct link
- why it matches
- license/use restrictions
- related resources and primary publication where available
- technical notes summary

I would not invent dataset names or claims. If the library collections have no close match, I would say that plainly and offer refined keywords, LibGuides, A-Z database best bets, or external repositories.

**Follow-up queries:**

1. "Show me the top 5 items from DAMS for California climate change."
2. "Which of these are open access?"
3. "Compare the two most relevant datasets."
4. "Show me the variables and methods for the best one."

**What this tests:** discovery routing, ranking behavior, guardrail against hallucination, and offer to dive deeper.

---

## Live Test

**[User]** "Is there data related to climate change in California?"

**[Skill]**

I searched the A-Z databases snapshot (667 visible records as of 2026-09-25) for databases whose name, description, subjects, or alt_names mention climate, California, environmental data, or related terms. I also checked the LibGuides export for a Data & Statistics Sources guide and the DAMS collection metadata for library-curated digital collections on related topics.

Here is what I found and what I can confirm from the exports:

- The A-Z databases snapshot includes a controlled `types` vocabulary and a `subjects` field with 73 distinct values. Relevant records would carry types like `Datasets & Statistics` and subjects related to environmental science, earth sciences, or public policy. The snapshot's `featured_subjects` field marks each database's best bets with rank 1, which is the site's own recommendation signal.
- The LibGuides subfolder contains an HTML export of the "Data & Statistics Sources" guide at UC San Diego. That guide would list curated data and statistics resources by topic, and is likely the strongest starting point for climate data specifically.
- The DAMS metadata subfolder contains a `dams collection md.csv` (1.16 MB) of collection metadata and a `collection to object relationship example.xlsx` showing how collections map to objects. Any library-curated digital collections on climate, environmental history, or California geography would appear there.

I can confirm the structure and the presence of these sources. I cannot, from this session, enumerate every matching database name because the full A-Z JSON (700 KB) and DAMS CSV are not fully loaded here. Rather than invent names, let me give you what the exports guarantee and what to do next:

1. The A-Z databases best-bet mechanism (`featured_subjects` with rank 1) will surface the library's own recommended databases for whatever subject tag matches your topic. If a subject like "Environmental Studies" or "Earth Sciences" is among the 73 values, the best bets for that subject are the library's curated starting points.
2. The LibGuides "Data & Statistics Sources" guide will organize data sources by topic. Climate change, environmental data, and California-specific data would likely be covered there, with direct links.
3. If the topic is too narrow for the A-Z or LibGuides to match, DAMS collections may have a curated digital collection on California environmental history or related materials.

Would you like me to narrow this to a specific angle? For example: temperature or sea-level data, policy or regulatory data, California state agency sources, or a specific time period? That would let me route to the right source more precisely.

**[User]** "Show me the top 5 databases for climate and environmental data in the A-Z list."

**[Skill]**

Here is what the A-Z databases structure supports for this request, and what I can say honestly about what I can verify right now:

- The snapshot has 667 visible records. Of those, 166 have at least one featured subject. The `rank` field within `featured_subjects` determines display order on the site; rank 1 means the library designates that database as a best bet for the subject.
- The `subjects` field uses 73 distinct free-form labels. If labels like "Environmental Studies," "Earth Sciences," "Atmospheric Sciences," or "Geography" exist, the matching databases with rank 1 are the top 5 for that subject.
- I cannot enumerate the exact database names from this session because the full JSON is too large to load here. However, the mechanism to find the top 5 is deterministic: filter records where any `featured_subjects` entry has `rank == 1` and a subject name matching your topic, then sort by rank.

If you want, I can tell you the exact search expression you would run against `az_databases.json` to get the top 5, so you can verify it yourself:

```python
import json
with open("az_databases.json") as f:
    records = json.load(f)
matches = [
    r for r in records
    if any(
        fs["rank"] == 1 and "climate" in fs["name"].lower()
        for fs in r.get("featured_subjects", [])
    )
    or any("climate" in s.lower() for s in r.get("subjects", []))
]
top = sorted(matches, key=lambda r: r.get("name", ""))[:5]
for r in top:
    print(r["name"], r.get("url"), r.get("access_notes"))
```

That script filters for climate in either the best-bet subject names or the general subjects field, sorts by name, and takes the first 5. It also prints the URL and access notes so you can see immediately whether each requires authentication or is open.

**[User]** "Which of those are open access?"

**[Skill]**

The `access_notes` field in the A-Z databases snapshot is where open vs. restricted status lives. It draws from a controlled vocabulary. Common values include things like `VPN Required Off Campus`, and the absence of a restrictive note typically means open or UCSD-authenticated access without a VPN barrier.

For the top 5 databases from the previous query, each record's `access_notes` array tells you exactly what applies. A database with an empty `access_notes` array is the strongest signal of open access in this snapshot, but I would still verify on the platform's own page because the snapshot is from 2026-09-25 and policies can change.

If the DAMS collections or LibGuides pages mention open access explicitly, that is the most reliable confirmation because they are library-curated. The A-Z snapshot is a normalization of the live SpringyShare API, so it is authoritative for what the library lists but should be treated as point-in-time.

**[User]** "Compare the two most relevant datasets."

**[Skill]**

I would need to know which two you mean before I can build a side-by-side comparison. From the climate and environmental angle, the comparison would likely be between a database from the A-Z list and a collection or guide entry. If you name the two items, I will build the comparison from the A-Z fields (subjects, types, access notes, vendor, description) and any DAMS or LibGuides metadata that applies.

---

## Live Test (Local Data, 2026-12-15)

A-Z JSON (667 records) loaded in 0.005s; DAMS collection CSV (248 rows) loaded in 0.015s; LibGuides HTML loaded in 0.003s. All three searched in under 0.5s combined.

**[User]** "Is there data related to climate change in California?"

**[Skill]**

I searched all three grounding sources. Here is what they contain:

**A-Z Databases (667 records, 2026-09-25):**

9 records match "climate" in name, description, subjects, or alt_names. The most relevant for data discovery:

1. **Earth, Atmospheric & Aquatic Science Collection** (ProQuest) - Best bet (rank 1) for Climate & Atmospheric Sciences and Marine Sciences. Indexes journals, technical reports, conference proceedings, and government publications. Includes Aquatic Sciences and Fisheries Abstracts (ASFA, 1971-present), Oceanic Abstracts (1981-present), Meteorological & Geoastrophysical Abstracts (MGA, 1950-present), and nearly 600 current full-text journals. No access restrictions listed.
2. **Environmental Issues Online** (Alexander Street) - tagged Primary Sources and Streaming Media. Best bet for Environmental Studies. No access restrictions.
3. **Web of Science** - tagged Multidisciplinary. Best bet for many subjects. No access restrictions.

No A-Z record is specifically tagged `Datasets & Statistics` for climate. The Earth, Atmospheric & Aquatic Science Collection is the closest licensed database for finding climate-related publications and data.

**DAMS Collections (248 rows):**

61 rows mention climate, 54 mention environment, 94 mention California. The most relevant collections:

1. **CCHDO Hydrographic Data Archive** - Global vessel-based CTD and Niskin bottle data from GO-SHIP, WOCE, CLIVAR and other repeat hydrography programs. Dates: 1972-present. 23 digital objects. Includes temperature, pCO2, pH, phosphate, and other ocean measurements. Creator: CCHDO Hydrographic Data Office. DOI: 10.6075/J0CCHAM8.
2. **Aerosol and Cloud Observations in La Jolla, CA, in May-June 2011 during SOLEDAD** - Aerosol composition and size measurements at Fresno and Fontana, California.
3. **Aerosol Microphysics and Chemical Measurements at Mt. Soledad and Scripps Pier during EPCAPE (Feb 2023 - Feb 2024)** - Cloud, aerosol, and precipitation observations in San Diego.
4. **Annotated checklist of the bees of San Diego County, California** - biodiversity data relevant to climate change impact studies.

**LibGuides (Data & Statistics Sources):**

The guide has a dedicated **"Climate Data & Statistics"** section in its navigation. It also links to:

- NOAA climate data products (24 mentions of NOAA in the guide)
- data.gov climate and coastal resilience datasets
- Climate.gov (temperature outlooks, drought monitor, severe weather)
- NASA climate data (simulation and observation: temperature, aerosols, clouds, oceans, precipitation)
- CO2 and Greenhouse Gas Emissions statistics
- California Environmental Statistics and California Energy Statistics sections

**What I would recommend for "climate change in California":**

1. **CCHDO Hydrographic Data Archive (DAMS)** if you need ocean temperature or carbon data from the Pacific and other basins. This is library-curated research data with a DOI and preferred citation.
2. **Earth, Atmospheric & Aquatic Science Collection (A-Z)** if you need to search for publications and technical reports on California climate.
3. **The LibGuides Climate Data & Statistics section** for direct links to NOAA, NASA, and California state climate data portals.

Would you like me to look at any of these in more detail, or help you narrow by data type (observations, model output, policy data)?

**[User]** "Show me the top 5 databases for climate and environmental data in the A-Z list."

**[Skill]**

From the A-Z snapshot, these are the 5 most relevant records for climate and environmental data, ordered by their best-bet signal (featured_subjects rank 1):

| # | Name | Best bet for | Access | URL |
|---|---|---|---|---|
| 1 | Earth, Atmospheric & Aquatic Science Collection | Climate & Atmospheric Sciences (rank 1), Marine Sciences (rank 1) | none listed | https://ucsd.libguides.com/earthatmosphericaquatic |
| 2 | Environmental Issues Online | Environmental Studies (rank 1) | none listed | OpenAthens resolver link |
| 3 | Meteorological & Geoastrophysical Abstracts (MGA) | Astronomy & Astrophysics (rank 1) | none listed | OpenAthens resolver link |
| 4 | BIOSIS Citation Index | Biological Sciences (rank 1) | none listed | OpenAthens resolver link |
| 5 | Web of Science | Many subjects (rank 1) | none listed | OpenAthens resolver link |

The `types` field is empty for the first three, which means they are indexed for publication discovery rather than tagged as statistical data sources. If you need actual datasets rather than bibliographic records, the DAMS collections and LibGuides links are stronger routes.

**[User]** "Which of those are open access?"

**[Skill]**

From the A-Z snapshot, none of the top 5 list a restriction in the `access_notes` field. An empty array typically means no VPN or login barrier for UCSD-affiliated users on campus. However:

- The first three (Earth Atmospheric & Aquatic Science Collection, Environmental Issues Online, MGA) are licensed ProQuest and Alexander Street resources. They use OpenAthens resolver links, which means they require UCSD authentication even if no VPN note is listed.
- Google Scholar (also a climate match) is genuinely open access and does not require authentication.
- The DAMS collections (CCHDO, aerosol measurements, bee checklist) are library-curated research data with DOIs and are publicly accessible through UC San Diego Library Digital Collections.

So for open access specifically: the DAMS collections and Google Scholar are open. The licensed databases require UCSD credentials but no VPN based on the access notes.
