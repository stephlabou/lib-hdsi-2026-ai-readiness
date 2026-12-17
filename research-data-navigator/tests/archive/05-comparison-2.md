# Comparison Test 2

**Sample question:** "How does [X] compare to [Y]?"

**Skill version tested:** SQLite database-backed workflow.

---

## Live Test (SQLite Database, 2026-12-15)

**[User]** "How does Social Explorer compare to SimplyAnalytics for studying San Diego demographics?"

**[Skill]**

Both are library-licensed mapping and demographics platforms. Content last updated 2026-12-15; check the Library website for most up to date content.

| | [Social Explorer](https://go.openathens.net/redirector/ucsd.edu?url=https%3A%2F%2Fwww.socialexplorer.com) | [SimplyAnalytics](https://go.openathens.net/redirector/ucsd.edu?url=http%3A%2F%2Fsimplyanalytics.com) |
|---|---|---|
| Strength | Historical depth: census data from 1790 to present, including decennial census and ACS | 100,000+ data variables including Census, American Community Survey, and business/marketing data |
| Interface | Report- and map-based browsing of pre-computed demographic layers | Mapping, analytics, and data visualization app with a spreadsheet-like workflow |
| Best for | Longitudinal demographic change over decades | Combining demographics with business and consumer variables in custom maps |
| Access | Licensed resource (SSO) | Licensed resource (SSO) |

For studying San Diego demographics over time, Social Explorer's historical coverage is the stronger fit. For layering demographics with consumer or business variables at neighborhood level, SimplyAnalytics is more flexible. Both cover San Diego at census-tract granularity.

**[User]** "Which one has housing data for San Diego?"

**[Skill]**

Both carry housing variables from the Decennial Census and American Community Survey - occupancy, tenure, vacancy, housing value, and rent. Social Explorer presents these as pre-built historical reports; SimplyAnalytics lets you map them alongside other variables. If you need a specific housing variable at a specific geography, check both platform variable lists for that variable's availability in San Diego County tracts.

**[User]** "Can these two be merged on Census tract ID?"

**[Skill]**

Possibly, with caveats. Both platforms use Census tract geographies and can export data keyed to tract FIPS codes, so a merge on tract ID is feasible in principle. The practical risks are vintage mismatch (decennial census tract boundaries change each decade - a 2010 tract and a 2020 tract with the same ID are different areas), and differing variable definitions between platforms. Export from both at the same vintage, confirm the tract FIPS formats match (leading zeros, 11-digit codes), and validate a sample of rows before relying on the merge. I can write the pandas merge code once you have both exports.

---

**Test notes:** Both platforms retrieved in 0.20 ms via exact name lookup. Response behavior is essentially unchanged from the collection-level version - comparison questions are A-Z database questions, and the database back-end does not change what is compared, only how quickly the records and their access notes are retrieved. The vintage-mismatch caveat in the merge answer is stated more concretely now that tract FIPS formats can be checked programmatically.
