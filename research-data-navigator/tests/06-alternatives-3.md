# Alternatives Test 3

**Sample question:** "I cannot find suitable data."

**Skill version tested:** Ranking-aware workflow.

---

## Live Test (SQLite Database, 2026-12-15)

**[User]** "I cannot find suitable data on homelessness in San Diego County."

**[Skill]**

Homelessness-specific data isn't held in UC San Diego Research Data Collections - I checked both the collection and dataset indexes and found no direct matches. The nearest library items are [Wildfire Data Analysis: Predicting Risk and Severity in San Diego County](https://library.ucsd.edu/dc/object/bb3077072p) and [Data from: Overcrowded Housing Reduces COVID-19 Mitigation Measures and Lowers Emotional Health Among San Diego Refugees from September to November of 2020](https://library.ucsd.edu/dc/object/bb8952978n), but nothing focused on homelessness counts or services. Content last updated 2026-12-15; check the Library website for most up to date content.

The best sources are external:

- [San Diego Regional Data Library](https://data.sandiegodata.org/) - hosts a [downtown San Diego homeless survey dataset](https://data.sandiegodata.org/dataset/sandiegodata-org-downtown-homeless-survey/).
- [Census Data](https://data.census.gov/) - housing, income, and demographic variables that homelessness research commonly joins; free, no login.
- [Social Explorer](https://go.openathens.net/redirector/ucsd.edu?url=https%3A%2F%2Fwww.socialexplorer.com) (licensed resource, SSO) - tract-level demographic context.
- [Regional Task Force on the Homeless](https://www.rtfhsd.org/) - Point-in-Time count reports for San Diego County (not in Library holdings).

**[User]** "The data I found is statewide but I need it at the county level."

**[Skill]**

Filter statewide sources to San Diego County geography before pulling variables - in Census Data, select the county as your geography. The Regional Data Library dataset is already downtown-specific. If your statewide source publishes county files, tell me which one and I can help you filter it.

**[User]** "What if I need data from before 1990?"

**[Skill]**

Pre-1990 homelessness data is genuinely scarce - standardized Point-in-Time counts began much later. Options: historical Census housing variables (vacancy, overcrowding) as proxies via Social Explorer back to 1790; historical newspaper archives for contemporaneous reporting; and archival collections. Tell me the time window and question, and I can check whether any Research Data Collections datasets from that era cover San Diego housing conditions.

---

**Test notes:** DAMS verified zero hits at both tiers (collection: 0.11 ms; object: 0.17 ms) - the two-tier confirmation makes "not in library collections" stronger than the -2 version, which only checked the object tier. Near-miss data search ran at 0.27 ms with data filtering. One ranking wrinkle surfaced: in the tag-prioritized A-Z query, free Census Data ranked below tagged but weaker-fit entries (IBISWorld, Sports Market Analytics) because it is untagged. The response overrode the ranking by moving Census Data to the top of the external list - the right judgment per the skill's verification rule (data.census.gov is plainly a data source), but it shows the tag-priority ordering needs a verification override path to be stated explicitly.
