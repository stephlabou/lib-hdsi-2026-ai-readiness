# Analysis Test 1

**Sample question:** "Help me analyze X" / "Show me what statistical data the library has."

**Skill version tested:** Updated SKILL.md with user-facing framing, result ordering, and link formatting rules.

---

## Live Test (Updated Skill, Local Data, 2026-12-15)

**[User]** "What statistical data sources does the library have?"

**[Skill]**

The library lists 28 statistical data sources across business, economics, political science, government information, and related subjects. Content last updated 2026-09-25; check the Library website for most up to date content.

Here are the ones that are best bets for specific subjects:

- [SimplyAnalytics](https://ucsd.libguides.com/simplyanalytics) (licensed resource, SSO) - best bet for Business, GIS, Market Research, and Urban Studies & Planning. Mapping and data visualization with 100,000+ variables including US Census, ACS, consumer spending, election data, and CDC PLACES health data. Available down to block group level. Limited to 5 simultaneous users.
- [Social Explorer](https://ucsd.libguides.com/socialexplorer) (licensed resource, SSO) - best bet for Urban Studies & Planning. US Census and ACS data from 1790 to present with Census tract boundaries from 1940. Includes elections, business patterns, environmental summary, health, religion, and crime data.
- [IBISWorld Industry Intelligence](https://ucsd.libguides.com/ibis) (licensed resource, SSO) - best bet for Business and Market Research. Industry reports with market data.
- [Wharton Research Data Services (WRDS)](https://ucsd.libguides.com/wrds) (Registration Required) - best bet for Accounting & Taxation, Business, and Economics. Financial and economic research data.
- [VoxGov](https://ucsd.libguides.com/voxgov) (licensed resource, SSO) - best bet for Government Information. US government data and publications.
- [EMIS Next Academic Research](https://ucsd.libguides.com/emis) (licensed resource, SSO) - best bet for Market Research. Company and industry data for emerging markets.

Other statistical data sources include:

- [Sage Data (formerly Data-Planet)](https://ucsd.libguides.com/sagedata) (licensed resource, SSO) - statistical datasets across business, economics, GIS, government information, international studies, and political science.
- [ICPSR Data Archive](http://www.icpsr.umich.edu/) (login required for some features) - social science research data archive.
- [Historical Statistics of the United States](https://hsus.cambridge.org/HSUSWeb/HSUSEntryServlet) (VPN required off campus) - government agency statistics back to colonial times.
- [Roper Center for Public Opinion Research](https://ucsd.libguides.com/roper) (licensed resource, SSO) - public opinion polling data.
- [Indiastat](https://ucsd.libguides.com/indiastat) (licensed resource, SSO) - statistics for India.
- [UCLA Anderson Forecast](https://ucsd.libguides.com/anderson) (licensed resource, SSO) - California and US economic forecasts.

For a full list, see the [A-Z Databases](https://ucsd.libguides.com/az/databases) page and filter by the "Datasets & Statistics" type.

**[User]** "How many of those are best bets and for what subjects?"

**[Skill]**

6 of the 28 statistical data sources are best bets (rank 1) for at least one subject:

| Resource | Best bet for | Access |
|---|---|---|
| SimplyAnalytics | Business, GIS, Market Research, Urban Studies & Planning | licensed resource (SSO) |
| Social Explorer | Urban Studies & Planning | licensed resource (SSO) |
| IBISWorld Industry Intelligence | Business, Market Research | licensed resource (SSO) |
| Wharton Research Data Services | Accounting & Taxation, Business, Economics | Registration Required |
| VoxGov | Government Information | licensed resource (SSO) |
| EMIS Next Academic Research | Market Research | licensed resource (SSO) |

**[User]** "Can I analyze the metadata in the A-Z list itself?"

**[Skill]**

Yes. The library's A-Z database list is structured data, and you can analyze it directly. Here is a Python script to count how many databases are tagged as statistical sources and which ones are best bets:

```python
import json

with open("az_databases.json", encoding="utf-8") as f:
    records = json.load(f)

ds_stats = [r for r in records if "Datasets & Statistics" in r.get("types", [])]
print(f"Total databases: {len(records)}")
print(f"Tagged 'Datasets & Statistics': {len(ds_stats)}")

best_bets = [
    r for r in ds_stats
    if any(fs.get("rank") == 1 for fs in r.get("featured_subjects", []))
]
print(f"Of those, best bets (rank 1): {len(best_bets)}")

for r in best_bets:
    subjects = [fs["name"] for fs in r["featured_subjects"] if fs.get("rank") == 1]
    access = ", ".join(r.get("access_notes", [])) or "licensed resource (SSO)"
    print(f"  {r['name']} | best for: {', '.join(subjects)} | access: {access}")
```

This produces the results shown above: 28 statistical data sources out of 667 total databases, with 6 best bets.

**[User]** "What conclusions can I draw?"

**[Skill]**

From the actual metadata:

- 28 of 667 A-Z records (4.2%) are tagged as statistical data sources. The library's database list is dominated by bibliographic and discovery tools rather than statistical data.
- Only 6 of those 28 (21%) are designated as best bets. The library's own recommendation signal is used sparingly for data resources.
- The subjects are concentrated in Business (13 records), Economics (12), Political Science (9), International Studies (8), and Market Research (8). There is no statistical data source tagged for Climate & Atmospheric Sciences or Environmental Studies as a primary subject, even though the library has substantial climate research data in its Research Data Collections.
- 3 sources require registration (Datastream, LSEG Refinitiv, WRDS), 1 requires VPN off campus (Historical Statistics of the US), and 1 requires login for some features (ICPSR). The rest are licensed resources with SSO access.
- The vendor field is null for most records, meaning the library does not consistently record the platform provider.

What you cannot conclude: whether these sources actually contain the data you need for a specific research question. The metadata describes what the platform covers, not individual variables or observations.
