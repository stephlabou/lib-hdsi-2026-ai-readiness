# Analysis Test 3

**Sample question:** "Help me analyze X" / "Show me what statistical data the library has."

**Skill version tested:** Ranking-aware workflow with A-Z tag priority.

---

## Live Test (SQLite Database, 2026-12-15)

**[User]** "What statistical data sources does the library have?"

**[Skill]**

The Library's A-Z Databases list includes these statistics and datasets sources. Content last updated 2026-12-15; check the Library website for most up to date content.

- [Sage Data (formerly Data-Planet)](https://go.openathens.net/redirector/ucsd.edu?url=https%3A%2F%2Fdata.sagepub.com) (licensed resource, SSO) - Statistical datasets across multiple topics and sources.
- [Historical Statistics of the United States](https://hsus.cambridge.org/HSUSWeb/HSUSEntryServlet) (licensed resource) - US statistics from colonial times to the 2000s.
- [International Historical Statistics, 1750-2010](https://go.openathens.net/redirector/ucsd.edu?url=https%3A%2F%2Flink.springer.com%2Freferencework%2F10.1057%2F978-1-137-30568-8) (licensed resource, SSO) - Historical statistics for countries worldwide.
- [Social Explorer](https://go.openathens.net/redirector/ucsd.edu?url=https%3A%2F%2Fwww.socialexplorer.com) (licensed resource, SSO) - US census and demographic data, 1790-present.
- [EPS China Statistics](https://go.openathens.net/redirector/ucsd.edu?url=https%3A%2F%2Fwww.epsglobaldata.com) (licensed resource, SSO) - Economic and social statistics for China.
- [Indiastat](https://go.openathens.net/redirector/ucsd.edu?url=https%3A%2F%2Fwww.indiastat.com) (licensed resource, SSO) - Socio-economic statistics about India.
- [China Statistical Yearbooks (CNKI)](https://go.openathens.net/redirector/ucsd.edu?url=https%3A%2F%2Fdata.cnki.net) (licensed resource, SSO) and [Statistical Yearbooks from China Data Online](https://go.openathens.net/redirector/ucsd.edu?url=http%3A%2F%2Fchinadataonline.org) (licensed resource, SSO).
- [IBISWorld Industry Intelligence](https://go.openathens.net/redirector/ucsd.edu?url=https%3A%2F%2Fwww.ibisworld.com) (licensed resource, SSO) - Industry statistics and reports.

**[User]** "Can I analyze the metadata in the A-Z list itself?"

**[Skill]**

Yes. The A-Z metadata supports questions like: 28 of 667 databases are tagged "Datasets & Statistics"; which subjects have the most statistical sources; which are flagged as best bets. I can run that analysis directly and show counts and filters. What I can't do from the A-Z metadata alone is analyze the data inside those platforms - that requires logging in. Tell me which angle interests you.

**[User]** "What conclusions can I draw?"

**[Skill]**

None from this alone - the A-Z list tells you where statistical sources live, not what the data says. Pick a source, extract its data, and bring it back; I can help with code and descriptive statistics then, but I won't draw research conclusions for you.

---

**Test notes:** Tag-prioritized A-Z query ran in 2.00 ms. The change from -2: the top ten results are now all "Datasets & Statistics"-tagged entries. arXiv.org and PsychiatryOnline - the FTS noise flagged in the -2 run - no longer appear in the response at all. Sage Data (formerly Data-Planet), Mergent Archives, and International Historical Statistics surfaced for the first time because tag ordering promotes entries that FTS rank had buried. The count "28 of 667" comes directly from the is_datasets_stats flag.
