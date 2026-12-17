# Access Test 3

**Sample question:** "How do I access or download data [X]?"

**Skill version tested:** Ranking-aware workflow.

---

## Live Test (SQLite Database, 2026-12-15)

**[User]** "How do I access or download data from Historical Statistics of the United States?"

**[Skill]**

[Historical Statistics of the United States](https://hsus.cambridge.org/HSUSWeb/HSUSEntryServlet) is a licensed Cambridge University Press resource. The metadata notes it requires [VPN when accessed off campus](https://library.ucsd.edu/help/vpn). On campus it should resolve directly; off campus, connect through the UCSD VPN or use the [OpenAthens proxy link](https://go.openathens.net/redirector/ucsd.edu?url=https%3A%2F%2Fhsus.cambridge.org%2FHSUSWeb%2FHSUSEntryServlet) with your UCSD credentials. Content last updated 2026-12-15; check the Library website for most up to date content.

**[User]** "Do I need a VPN to download this off campus?"

**[Skill]**

Yes - the A-Z metadata explicitly flags "VPN Required Off Campus" for this resource. Connect via VPN before opening the site, or use the proxy link with SSO.

**[User]** "The download page says restricted access. What do I do?"

**[Skill]**

If you've authenticated through VPN or SSO and still see a restriction, the issue is likely account-level: Cambridge may require an individual account after institutional sign-in, or your session expired. Clear cookies, re-enter through the [proxy link](https://go.openathens.net/redirector/ucsd.edu?url=https%3A%2F%2Fhsus.cambridge.org%2FHSUSWeb%2FHSUSEntryServlet), and if it persists, [contact Library access support](https://library.ucsd.edu/help/access).

---

**Test notes:** Exact-name lookup in 0.39 ms. Response behavior unchanged from -2. This test exercises the A-Z access path, which the new ranking rules leave untouched; the resource itself is tag-flagged, so it ranks first in statistical queries as well.
