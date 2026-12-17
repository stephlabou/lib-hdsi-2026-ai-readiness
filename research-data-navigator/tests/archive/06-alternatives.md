# Alternatives Test

**Sample question:** "I cannot find suitable data."

**Simulated skill response:**

When nothing suitable surfaced, I would not just repeat the same search. I would:

- suggest refined keywords, synonyms, and related topic angles the user may not have tried
- point to relevant LibGuides for the domain
- recommend A-Z database best bets, prioritizing Datasets & Statistics types
- suggest external repositories when the library holdings do not cover the need
- explain access-request guidance for restricted resources
- hand off to UCSD Library research support or subject specialists when the skill's limits are reached

I would ask one short clarifying question about what "suitable" means to the user: wrong topic coverage, wrong time range, wrong geography, wrong data type, or access barrier. That distinction changes the recommendation. I would not claim nothing exists merely because nothing matched in the exports.

**Follow-up queries:**

1. "What if I need data from before 1990?"
2. "Are there international sources instead of US ones?"
3. "Can I request access to a restricted dataset?"
4. "Can I talk to a subject librarian about this?"

**What this tests:** fallback behavior, clarification of what "suitable" means, handoff to human support, and guardrail against claiming nonexistence.

---

## Live Test

**[User]** "I cannot find suitable data on homelessness in San Diego County."

**[Skill]**

Let me clarify what "suitable" means before I reroute, because that changes the recommendation entirely. Are you running into one of these?

- The data exists but is too broad (statewide or national, not county-level)
- The data is at the county level but the time range does not match
- The topic is right but the data type is wrong (you need point-in-time counts, service utilization records, survey data, or something else)
- You found sources but cannot access them

If you can tell me which of these is the blocker, I can route you more precisely. But I will also give you the general routing now so you are not stuck:

**What the library sources likely cover:**

- The A-Z databases snapshot has 667 visible records. Databases tagged `Datasets & Statistics` with subjects like `Social Sciences`, `Public Policy`, or `Sociology` are the most likely to carry homelessness, housing, or demographic data. The `featured_subjects` field with `rank == 1` identifies the library's own best bets for those subjects.
- The LibGuides "Data & Statistics Sources" guide would have a section on social or demographic data that might list county-level sources directly.
- The DAMS collections may have library-curated digital collections on San Diego history, urban development, or social conditions, but those are more likely to be archival materials than current homelessness statistics.

**What I cannot do:**

- Enumerate the specific database names from this session because the full A-Z JSON is not loaded here. I will not invent names.
- Confirm that a specific homelessness dataset exists inside any platform without visiting the platform itself.

**Refined keywords to try:** homelessness, point-in-time count, PIT, homeless services, housing insecurity, shelter utilization, Continuum of Care, San Diego Regional Task Force on the Homeless, CalHFA, HUD CoC data.

**External sources worth checking:** the U.S. Department of Housing and Urban Development (HUD) publishes Point-in-Time counts by Continuum of Care geography, which includes San Diego County. The San Diego Regional Task Force on the Homeless publishes local reports. Cal Matters and other California news organizations have compiled statewide datasets. These are outside the library's licensed holdings but are publicly available.

Would you like me to give you a specific search filter for the A-Z snapshot, or point you to the library's research support team for a deeper conversation?

**[User]** "The data I found is statewide but I need it at the county level."

**[Skill]**

That is the most common blocker for California research. Here are the routes that typically solve it:

1. **Check whether the state source has a county-level disaggregation.** Many California state agencies publish statewide summaries with a county breakdown available if you drill down or download a different file. The California Department of Housing and Community Development (HCD), for example, publishes homelessness data by CoC (Continuum of Care), and San Diego County is its own CoC.
2. **Look for a county-specific source.** San Diego County has its own Regional Task Force on the Homeless, which publishes local PIT counts and service data. The County of San Diego Health and Human Services Agency may also publish dashboards.
3. **Use the A-Z databases.** If a database tagged `Datasets & Statistics` with a `Public Policy` or `Social Sciences` subject carries California-specific data, it may have county-level detail. The `subjects` field (73 distinct values) and `featured_subjects` (rank 1 = best bet) can narrow this.

From the snapshot, the exact filter would be:

```python
import json

with open("az_databases.json") as f:
    records = json.load(f)

for r in records:
    if any(
        "policy" in s.lower() or "social" in s.lower() or "sociology" in s.lower()
        for s in r.get("subjects", [])
    ) and "Datasets & Statistics" in r.get("types", []):
        print(r["name"], "| subjects:", r.get("subjects"), "| access:", r.get("access_notes"))
```

**[User]** "What if I need data from before 1990?"

**[Skill]**

Historical data is a different search problem. Here is what changes:

- Most modern homelessness data starts in the 1980s or 1990s with the McKinney-Vento Act and the first Point-in-Time counts. Anything before that is likely to be scattered in archival records, news reports, or academic studies rather than a single downloadable dataset.
- The DAMS collections may have library-curated digital collections on San Diego social history, urban development, or specific communities. If the library has digitized archival materials on housing or homelessness in San Diego, that would appear in `dams collection md.csv`.
- The LibGuides guide may have a section on historical statistics or government documents that covers older data sources.

The honest boundary: the A-Z databases snapshot describes licensed databases, most of which carry recent data. For pre-1990 San Diego homelessness data, you are more likely to find material in archives, government documents, or digitized newspaper collections than in a modern statistical database. A subject librarian for history or urban studies would be the right person to talk to.

**[User]** "Can I talk to a subject librarian about this?"

**[Skill]**

Yes. The UCSD Library has subject specialists who can help you find data that is not easily discoverable through the A-Z list. You can reach them through the library's research support page or by finding the specialist for your subject area (Social Sciences, Urban Studies, or History would be the most relevant for this topic).

The library also offers research consultations where you can describe your exact question and get recommendations for sources that are not indexed in the standard search tools. That is the right escalation point when the skill's grounding sources do not cover the need.

I would not keep searching the A-Z snapshot for something it is unlikely to contain. The snapshot is strongest for licensed databases with recent coverage. For historical or locally specific data, a human librarian with knowledge of the archives and government document collections will do better.

---

## Live Test (Local Data, 2026-12-15)

All three grounding sources loaded locally and queried in under 0.5 seconds combined. This test returned actual results from A-Z, DAMS, and LibGuides.

**[User]** "I cannot find suitable data on homelessness in San Diego County."

**[Skill]**

I searched all three grounding sources for homelessness and housing data. Here is what each contains:

**A-Z Databases (667 records):**

- **Social Explorer** is the most directly relevant. It is tagged `Datasets & Statistics` and `GIS`, is a best bet (rank 1) for Urban Studies & Planning, and its description mentions "U.S. Census of Population and Housing & the American Community Survey (ACS)" and "data on ... health, religion, and crime." The ACS includes housing tenure, occupancy, and cost-burden tables that are the standard source for measuring housing insecurity at the county and tract level.
- No other A-Z record explicitly mentions homelessness or housing insecurity in its name, description, subjects, or alt_names.
- **Historical Statistics of the United States** (also D&S) carries historical economic and population statistics, which could provide context but is not a homelessness source.

**DAMS Collections (248 rows):**

- 242 of 248 rows mention San Diego. The collections are mostly research data from UCSD labs and field programs: aerosol measurements, bee checklists, genetic datasets, oceanographic data. None are specifically about homelessness or housing insecurity.
- The closest related collection is the **Abraham A. Palmer Lab Research Data Collection**, which appears to be a lab's research data deposit and may or may not be relevant.

**LibGuides (Data & Statistics Sources guide):**

- 27 occurrences of "homeless" and 69 occurrences of "housing" in the HTML text. The guide likely has a section on San Diego, California, and United States statistics that includes housing and social services data.
- The guide's "San Diego, California, and United States" section is visible in the navigation and would be the place to look for county-level sources.

**What I would recommend:**

1. **Start with Social Explorer** for Census and ACS housing data at the San Diego County level. You can pull tract-level housing tenure, vacancy, and cost burden. This is the most structured, downloadable data the library licenses.
2. **Check the LibGuides "Data & Statistics Sources" guide** for a San Diego or housing-specific section. The guide has 27 mentions of homelessness, which suggests it lists specific sources I have not fully parsed from the HTML.
3. **Look at external public sources:** HUD publishes Point-in-Time (PIT) counts by Continuum of Care geography, and San Diego County is its own CoC. The Regional Task Force on the Homeless publishes local reports. CalHFA and the California Department of Housing and Community Development publish state-level housing data with county breakdowns.

**What "suitable" means to you will change this routing.** If you need:
- Demographic and housing characteristics: Social Explorer
- PIT counts or service utilization: external HUD/RTFH sources
- Qualitative or archival material: the DAMS collections do not appear to cover this topic, so a subject librarian in Urban Studies or Sociology would be the right next step

Would you like me to look deeper into the LibGuides HTML for the specific homelessness sources it lists, or help you navigate Social Explorer's interface?

**[User]** "The data I found is statewide but I need it at the county level."

**[Skill]**

That is the most common granularity gap for California research. Here is what the sources support:

**Social Explorer** lets you drill down to Census tract level for San Diego County. The ACS tables include housing tenure, occupancy, cost burden, and related variables. This is the strongest library-licensed source for county-level housing and demographic data.

**The LibGuides guide** has a "San Diego, California, and United States" section in its navigation. That section likely lists county-level sources for education, health, and social data. I can extract the specific links from the HTML if you want.

**External sources with county-level data:**

- **HUD CoC PIT counts:** San Diego County is its own Continuum of Care. HUD publishes annual PIT counts by CoC, available at hudexchange.info.
- **Regional Task Force on the Homeless (RTFH):** publishes San Diego-specific dashboards and reports at rtfhsd.org.
- **California HCD:** publishes homelessness and housing data with county breakdowns at hcd.ca.gov.
- **Census Bureau ACS:** available directly at data.census.gov, filtered to San Diego County. This is the same data Social Explorer packages but can be downloaded free.

If the statewide source you found has a downloadable dataset, it may include a county column that was not visible in the summary view. That is worth checking before looking elsewhere.

**[User]** "What if I need data from before 1990?"

**[Skill]**

This is where the library sources get thin. From what I can see:

- Social Explorer's Census data goes back to 1790, with tract boundaries from 1940. Historical Census data includes housing counts and occupancy but not modern homelessness categories (which postdate the McKinney-Vento Act of 1987).
- The DAMS collections are research data deposits from UCSD labs. They do not appear to have historical homelessness or housing policy archives.
- Historical Statistics of the United States (D&S in A-Z) has colonial-era to recent statistics on population, housing, and economy but would not have homelessness-specific categories.
- The LibGuides guide has 27 homelessness mentions. Some may point to historical sources, but I would need to parse the HTML more carefully to confirm.

For pre-1990 San Diego homelessness data, the most likely sources are:

1. **Digitized newspaper archives.** The A-Z list includes the San Diego Union Historical (1871-1992) and San Diego Evening Tribune Historical (1895-1992), both tagged `News & Newspapers` with subject `United States History`. These would have contemporary reporting on homelessness and housing in San Diego, though not as structured data.
2. **Government documents and archives.** HUD was created in 1965; the Department of Health, Education, and Welfare and predecessor agencies published housing reports before that. The UCSD Library's government documents collection may have these.
3. **A subject librarian** in History or Urban Studies would know whether the library has archival materials or can point you to external archives.

The honest boundary: the library's structured data sources do not appear to cover pre-1990 homelessness specifically. The newspaper archives and government documents are the most promising local routes, and a subject librarian would be the right person to help navigate them.
