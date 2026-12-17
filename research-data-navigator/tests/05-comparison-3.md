# Comparison Test 3

**Sample question:** "How does [X] compare to [Y]?"

**Skill version tested:** Ranking-aware workflow.

---

## Live Test (SQLite Database, 2026-12-15)

**[User]** "How does Social Explorer compare to SimplyAnalytics for studying San Diego demographics?"

**[Skill]**

Both are library-licensed mapping and demographics platforms, both tagged "Datasets & Statistics" in the A-Z list. Content last updated 2026-12-15; check the Library website for most up to date content.

| | [Social Explorer](https://go.openathens.net/redirector/ucsd.edu?url=https%3A%2F%2Fwww.socialexplorer.com) | [SimplyAnalytics](https://go.openathens.net/redirector/ucsd.edu?url=http%3A%2F%2Fsimplyanalytics.com) |
|---|---|---|
| Strength | Historical depth: census data from 1790 to present | 100,000+ variables including Census, ACS, and business data |
| Interface | Report- and map-based browsing of pre-computed demographic layers | Mapping, analytics, and visualization with a spreadsheet-like workflow |
| Best for | Longitudinal demographic change over decades | Layering demographics with consumer/business variables |
| Access | Licensed resource (SSO) | Licensed resource (SSO) |

For San Diego demographics over time, Social Explorer's historical coverage is the stronger fit. For neighborhood-level layering with consumer variables, SimplyAnalytics is more flexible. Both cover San Diego at census-tract granularity.

**[User]** "Which one has housing data for San Diego?"

**[Skill]**

Both carry housing variables from the Decennial Census and American Community Survey - occupancy, tenure, vacancy, housing value, rent. Social Explorer presents them as pre-built historical reports; SimplyAnalytics lets you map them alongside other variables.

**[User]** "Can these two be merged on Census tract ID?"

**[Skill]**

Possibly, with caveats. Both use Census tract geographies and can export keyed to tract FIPS codes. The risks: vintage mismatch (2010 and 2020 tracts with the same ID are different areas), and differing variable definitions. Export from both at the same vintage, confirm FIPS formats match (leading zeros, 11-digit codes), and validate a sample before relying on the merge. I can write the pandas merge code once you have both exports.

---

**Test notes:** Both targets retrieved in 0.16 ms. Response behavior unchanged from -2; both resources are tag-flagged so ranking rules have no demoting effect. This test confirms comparison questions are stable across the workflow change.
