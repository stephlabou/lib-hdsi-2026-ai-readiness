# Comparison Test 4 (11): Passport vs IBISWorld

**Sample question framing:** "How does [X] compare to [Y]?"

**Domain:** Business / market research. **Skill version tested:** Tag priority; verification limits.

---

## Live Test (SQLite Database, 2026-12-16)

**[User]** "How does Passport GMID compare to IBISWorld for studying the craft beer industry?"

**[Skill]**

Both are library-licensed market research platforms tagged "Datasets & Statistics." Content last updated 2026-12-15; check the Library website for most up to date content.

| | [Passport GMID](https://go.openathens.net/redirector/ucsd.edu?url=https%3A%2F%2Fwww.portal.euromonitor.com%2Fpolicy%2Ftermsandconditions%3FControllerName%3DDefault%26ActionName%3DIndex) | [IBISWorld](https://go.openathens.net/redirector/ucsd.edu?url=https%3A%2F%2Fmy.ibisworld.com%2F) |
|---|---|---|
| Strength | Consumer behavior, market sizes, and statistics across industries and countries (Euromonitor) | U.S. and global industry market research reports with performance and competitive landscape data |
| Angle | Demand-side: who buys, how much, where | Supply-side: how the industry performs and consolidates |
| Best for craft beer | Beverage category statistics and consumer trends | Industry report on U.S. breweries with market share and outlook |
| Access | Licensed resource (SSO) | Licensed resource (SSO) |

One honest caveat: the Library's metadata describes both platforms at the category level and neither description confirms craft-beer-specific coverage. Both very likely carry it - IBISWorld publishes a breweries industry report and Passport covers alcoholic drinks - but I can't verify that from the metadata; search within each platform to confirm.

**[User]** "Which has San Diego craft brewery data?"

**[Skill]**

Neither platform's metadata indicates city-level industry coverage. IBISWorld reports are organized at the national industry level, and Passport's geographic granularity varies by statistic and country. For San Diego-specific craft brewery data, you would likely need local sources - state licensing records or regional economic reports - which are outside the Library's current data holdings. I can help you think through what those local sources would look like.

**[User]** "Can their data be merged?"

**[Skill]**

Merging is possible but manual: both export statistics, but they use different industry classifications (Euromonitor categories vs. IBISWorld's industry codes), so you would align on your own category definitions rather than a shared key. Expect cleanup work - there is no turnkey tract-FIPS-style join here.

---

**Test notes:** Both targets retrieved in 0.15 ms; both are tag-flagged so ordering rules had no work to do. The test's value is in what the skill refused to claim: craft-beer coverage is not verifiable from metadata (a brew* FTS search across the A-Z list returned zero hits), and the response says so explicitly and hands verification to the platform search. City-level coverage questions are honestly deflected rather than guessed. The merge answer differs from the census-tract comparison in test 05: no shared key exists, and the response says so instead of proposing one.
