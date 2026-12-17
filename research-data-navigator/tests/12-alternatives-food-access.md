# Alternatives Test 4 (12): Food access

**Sample question framing:** "I cannot find suitable data."

**Domain:** Food systems / public health. **Skill version tested:** Data-share collection filter; zero-hit verification.

---

## Live Test (SQLite Database, 2026-12-16)

**[User]** "I cannot find suitable data on food access and food insecurity in San Diego."

**[Skill]**

Food access and food insecurity data isn't held in UC San Diego Research Data Collections - I checked both tiers and found no direct matches. Content last updated 2026-12-15; check the Library website for most up to date content.

The strongest sources are government and open data portals, surfaced through the Library's guide to Data & Statistics sources:

- [USDA Food Access dataset](https://www.datalumos.org/datalumos/project/101441/version/V1/view;jsessionid=DD5DAA950329FB62635B9C59ACBA07B4) (DataLumos archive) - the USDA's food access research data, including the Food Access Research Atlas.
- [USDA ERS Food Prices and Spending](https://www.ers.usda.gov/data-products/ag-and-food-statistics-charting-the-essentials/food-prices-and-spending/) - national food spending and price statistics.
- [USDA National Agriculture Statistics Service - California](https://www.nass.usda.gov/Statistics_by_State/California/index.php) - California agriculture statistics.
- [Food Security Portal](http://www.foodsecurityportal.org/api) - international food security data with an API.
- [World Bank Health Nutrition and Population Statistics](https://databank.worldbank.org/source/health-nutrition-and-population-statistics) - nutrition indicators by country.

For San Diego-specific food insecurity data, the Library's holdings don't include a regional dataset; the county's own public health assessments and 2-1-1 San Diego service data are the usual local sources, but verify those directly.

**[User]** "What about historical trends - data from before 2010?"

**[Skill]**

The grounded sources above are mostly current-period. For historical food access trends, USDA ERS data products often carry multi-decade series, and the Food Security Portal covers longer international windows. San Diego-specific historical food insecurity data is unlikely to exist in standardized form - local health surveys (like the California Health Interview Survey, which covers San Diego County) are the best bet for time series, though CHIS itself is not in the Library's current A-Z tagging.

**[User]** "Can you point me to the library databases for food research?"

**[Skill]**

The A-Z list has [Food Studies Online](https://go.openathens.net/redirector/ucsd.edu?url=http%3A%2F%2Fsearch.alexanderstreet.com%2Ffood) and [Food and Drink in History](https://go.openathens.net/redirector/ucsd.edu?url=https%3A%2F%2Fwww.foodanddrink.amdigital.co.uk%2F) (both licensed resources, SSO), but checking what they are: historical archive collections - primary sources and digitized materials about food culture, not current food access statistics. They fit a food history project, not this one. If you want statistical databases, the USDA and World Bank links above are the stronger path.

---

**Test notes:** Zero-hit verification ran at both tiers (0.11/0.17 ms). The data-share collection filter silently removed the one collection-tier match (a urinary biomarker project that matched "nutrition," data_share 0) - the filter working as designed and keeping the zero-hit claim clean. LibGuides supplied the strongest alternatives (USDA Food Access via DataLumos, Food Security Portal, USDA ERS). The follow-up where the skill checks what Food Studies Online actually is (an archive, not a data source) is the verification rule doing real work in the alternatives framing. CHIS is mentioned as domain knowledge with an explicit "not in current tagging" caveat rather than presented as a library holding.
