# Access Test 4 (10): IBISWorld

**Sample question framing:** "How do I access or download data from [X]?"

**Domain:** Industry / market research. **Skill version tested:** Corrected structure.

---

## Live Test (SQLite Database, 2026-12-16)

**[User]** "How do I access or download data from IBISWorld?"

**[Skill]**

[IBISWorld Industry Intelligence](https://go.openathens.net/redirector/ucsd.edu?url=https%3A%2F%2Fmy.ibisworld.com%2F) is a licensed resource - sign in with your UCSD credentials through the library link (SSO). It provides U.S. and global industry market research reports, including specialized reports for emerging industries. Reports include industry statistics, performance outlooks, and competitive landscape data, downloadable as PDFs and Excel files within the platform. Content last updated 2026-12-15; check the Library website for most up to date content.

**[User]** "Do I need a VPN to download this off campus?"

**[Skill]**

No VPN requirement is flagged in the Library's metadata for this resource. The library link goes through OpenAthens, which handles off-campus authentication via SSO on its own - just use the library's link rather than going to ibisworld.com directly.

**[User]** "Is there a citation requirement?"

**[Skill]**

IBISWorld reports should be cited as industry reports; the platform's own guidance suggests citing the report title, IBISWorld as publisher, and the date. Check the terms within the platform for the current required format - I can't verify the exact wording from the Library's metadata alone.

---

**Test notes:** Lookup in 0.2 ms. Access framing followed the corrected rules: SSO labeling comes from the go.openathens.net URL, the empty access_notes field is handled by the "licensed resource (SSO)" rule rather than the removed public-download flag, and citation guidance defers to platform terms. The VPN answer is now grounded in what the metadata actually says (no VPN flag) instead of a generic assumption.
