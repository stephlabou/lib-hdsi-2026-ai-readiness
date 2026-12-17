# Alternatives Test 2

**Sample question:** "I cannot find suitable data."

**Skill version tested:** SQLite database-backed workflow.

---

## Live Test (SQLite Database, 2026-12-15)

**[User]** "I cannot find suitable data on homelessness in San Diego County."

**[Skill]**

Homelessness-specific data isn't held in UC San Diego Research Data Collections - I searched the dataset index and found no direct matches. There are some related items (a San Diego housing data analysis project, a study of overcrowded housing and COVID-19 mitigation), but nothing focused on homelessness counts or services. Content last updated 2026-12-15; check the Library website for most up to date content.

The best sources for this are external:

- [San Diego Regional Data Library](https://data.sandiegodata.org/) - hosts a [homelessness dataset](https://data.sandiegodata.org/dataset/sandiegodata-org-downtown-homeless-survey/) from downtown San Diego counts.
- [Census Data](https://data.census.gov/) - housing, income, and demographic variables that homelessness research commonly joins.
- [Social Explorer](https://go.openathens.net/redirector/ucsd.edu?url=https%3A%2F%2Fwww.socialexplorer.com) (licensed resource, SSO) - for tract-level demographic context.
- [Family & Society Studies Worldwide](https://research.ebsco.com/c/xuxb7f/search/advanced/filters?db=fss) (licensed resource, SSO) - indexes research literature with associated datasets on family and housing issues.
- [Regional Task Force on the Homeless](https://www.rtfhsd.org/) - Point-in-Time count reports for San Diego County (check their site directly; not in Library holdings).

**[User]** "The data I found is statewide but I need it at the county level."

**[Skill]**

For county-level San Diego data, filter statewide sources to the county geography or use county-specific sources. In Census Data, select San Diego County as the geography before pulling variables. The Regional Data Library dataset is already downtown-specific. If the statewide source you found publishes county files (many California state datasets do), tell me which one and I can help you filter it.

**[User]** "What if I need data from before 1990?"

**[Skill]**

Pre-1990 homelessness data is genuinely scarce - standardized Point-in-Time counts began much later. Options: historical Census housing variables (vacancy, overcrowding) as proxies, available in Social Explorer back to 1790 for tract-level data; historical newspaper archives for contemporaneous reporting; and archival collections. If you tell me the time window and the question, I can check whether any Research Data Collections datasets from that era cover San Diego housing conditions.

---

**Test notes:** DAMS search for homelessness variants ran in 0.22 ms and correctly returned zero hits, enabling the honest "not in library collections" framing rather than padding. Near-miss searches (san diego housing: 0.33 ms; san diego health survey: 0.30 ms) surfaced the overcrowded housing COVID study and California Tobacco Surveys as context items. LibGuides retrieval at 0.21 ms surfaced the San Diego Regional Data Library homelessness dataset, which the previous response version had surfaced through different guide parsing. The zero-hit DAMS result is the workflow behaving as designed: the database makes "not in collections" verifiable rather than an impression.
