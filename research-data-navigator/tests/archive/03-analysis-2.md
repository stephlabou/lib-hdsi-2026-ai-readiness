# Analysis Test 2

**Sample question:** "Help me analyze X" / "Show me what statistical data the library has."

**Skill version tested:** SQLite database-backed workflow.

---

## Live Test (SQLite Database, 2026-12-15)

**[User]** "What statistical data sources does the library have?"

**[Skill]**

The Library's A-Z Databases list includes several sources focused on statistics and datasets. Content last updated 2026-12-15; check the Library website for most up to date content.

- [EPS China Statistics](https://go.openathens.net/redirector/ucsd.edu?url=https%3A%2F%2Fwww.epsglobaldata.com) (licensed resource, SSO) - National, provincial, city, and county-level economic and social statistics for China.
- [Indiastat](https://go.openathens.net/redirector/ucsd.edu?url=https%3A%2F%2Fwww.indiastat.com) (licensed resource, SSO) - Socio-economic statistics about India from published government sources.
- [China Statistical Yearbooks (CNKI)](https://go.openathens.net/redirector/ucsd.edu?url=https%3A%2F%2Fdata.cnki.net) (licensed resource, SSO) - Statistical yearbooks covering China's economy, population, and society.
- [Historical Statistics of the United States](https://hsus.cambridge.org/HSUSWeb/HSUSEntryServlet) (licensed resource) - Millennium edition covering colonial times to 2000s.
- [Statistical Yearbooks from China Data Online](https://go.openathens.net/redirector/ucsd.edu?url=http%3A%2F%2Fchinadataonline.org) (licensed resource, SSO) - Yearbooks by province and city.
- [China Data Online](https://go.openathens.net/redirector/ucsd.edu?url=http%3A%2F%2Fchinadataonline.org) (licensed resource, SSO) - Monthly and annual macroeconomic statistics.

**[User]** "Can I analyze the metadata in the A-Z list itself?"

**[Skill]**

Yes. The A-Z metadata supports questions like: how many databases are tagged "Datasets & Statistics" (84 of 667 entries), which subjects have the most statistical sources, and which are flagged as best bets. I can run that analysis on the exported metadata directly and show you counts and filters. What I can't do from the A-Z metadata alone is analyze the underlying statistical data inside those databases - that requires logging into each platform. Tell me which angle interests you and I'll run it.

**[User]** "What conclusions can I draw?"

**[Skill]**

None from this alone - the A-Z list tells you where statistical sources live, not what the data says. If your goal is a statistics assignment or literature-informed analysis, pick a source from the list, extract its data, and bring it back for analysis. I can help with code generation and descriptive statistics at that point, but I won't draw research conclusions for you.

---

**Test notes:** A-Z FTS query ran in 1.65 ms. Two unexpected hits surfaced in the top eight for "statistics": arXiv.org and PsychiatryOnline Premium - FTS matches on description text about statistics rather than statistical data sources. The skill should filter or downrank these when the user asks for statistical data sources specifically. This ranking noise did not affect the final response because the response prioritized "Datasets & Statistics" tagged entries.
