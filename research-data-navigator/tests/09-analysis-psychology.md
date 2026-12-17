# Analysis Test 4 (09): Psychology data sources

**Sample question framing:** "Show me what [domain] data the library has."

**Domain:** Psychology / cognitive science. **Skill version tested:** A-Z tag priority + verification rule.

---

## Live Test (SQLite Database, 2026-12-16)

**[User]** "What data sources does the library have for psychology research?"

**[Skill]**

Two kinds of sources, with different data content. Content last updated 2026-12-15; check the Library website for most up to date content.

**UC San Diego Research Data Collections** holds actual psychology research datasets:

- [Keith Rayner Eye Movements in Reading Data Collection](https://library.ucsd.edu/dc/collection/bb95920960) - 16 datasets from classic eye-tracking experiments on reading, spanning perceptual span, preview benefits, and word skipping in skilled and deaf readers.
- Plus deposit-level datasets on [emotional health among San Diego refugees](https://library.ucsd.edu/dc/object/bb8952978n) and [interviewer coethnicity effects in African survey data](https://library.ucsd.edu/dc/object/bb9285436q).

**A-Z Databases:**

- [ICPSR Data Archive](http://www.icpsr.umich.edu/) - the major archive for social and behavioral science datasets, including survey data used in psychology research. Some features require a login.
- [PsycTESTS](https://go.openathens.net/redirector/ucsd.edu?url=https%3A%2F%2Fwww.proquest.com%2Fpsyctests%2Fadvanced%3Faccountid%3D14524) (licensed resource, SSO) - psychological tests, measures, and instruments, with some full-text test materials.
- [PsycINFO](https://go.openathens.net/redirector/ucsd.edu?url=https%3A%2F%2Fwww.proquest.com%2Fpsycinfo%2Fadvanced%3Faccountid%3D14524) (licensed resource, SSO) - the literature index for psychology; useful for finding papers that describe datasets, but it is not a data source itself.

**[User]** "Can I analyze the metadata in the A-Z list itself?"

**[Skill]**

Yes - and in this domain it produces an interesting result: none of the psychology-specific databases (PsycINFO, PsycArticles, PTSDpubs, PsychiatryOnline) are tagged "Datasets & Statistics" in the A-Z list, because they index literature rather than data. The one tagged behavioral-science entry is ICPSR. So the A-Z tagging itself tells you where the data is. I can break that down further by subject if useful.

**[User]** "What conclusions can I draw?"

**[Skill]**

None from source lists alone - they tell you where data lives, not what it shows. For an actual analysis, pick a dataset (the Rayner eye-tracking collection is fully downloadable), extract it, and bring it back; I can help with code and descriptive statistics, but not research conclusions.

---

**Test notes:** DAMS check found a genuinely relevant collection the previous tests never touched: Keith Rayner Eye Movements in Reading (16 objects, data_share 0.94), which correctly resolves at collection level. A-Z test exercised the verification rule heavily: zero psychology entries carry the Datasets & Statistics tag, so the response was built by verifying untagged matches - ICPSR (tagged, verified data archive) leads, PsycTESTS (untagged, verified as an instrument archive) is included as data-adjacent, and literature indexes are explicitly framed as not-data. This is the first test where the tag list was empty for the domain and judgment did the ranking - it held up, but it also shows the tag rule is a sorting aid, not a completeness guarantee.
