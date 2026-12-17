# Access Test 2

**Sample question:** "How do I access or download data [X]?"

**Skill version tested:** SQLite database-backed workflow.

---

## Live Test (SQLite Database, 2026-12-15)

**[User]** "How do I access or download data from Historical Statistics of the United States?"

**[Skill]**

[Historical Statistics of the United States](https://hsus.cambridge.org/HSUSWeb/HSUSEntryServlet) is a licensed Cambridge University Press resource. The metadata notes it requires [VPN when accessed off campus](https://library.ucsd.edu/help/vpn). On campus it should resolve directly; off campus, connect through the UCSD VPN or use the [library's proxy link](https://go.openathens.net/redirector/ucsd.edu?url=https%3A%2F%2Fhsus.cambridge.org%2FHSUSWeb%2FHSUSEntryServlet) with your UCSD credentials. Content last updated 2026-12-15; check the Library website for most up to date content.

**[User]** "Do I need a VPN to download this off campus?"

**[Skill]**

Yes - the A-Z metadata explicitly flags "VPN Required Off Campus" for this resource. Connect via [AnyConnect VPN](https://lib.ucsd.edu/vpn) before opening the site, or use the OpenAthens proxy link with SSO.

**[User]** "Is there a citation requirement for this data?"

**[Skill]**

Cambridge asks users to cite the source in publications; the standard citation is: Carter, Susan B., et al. "Historical Statistics of the United States." Cambridge University Press. Check the platform's terms page for the exact required wording - I can't verify the current terms from the metadata alone.

**[User]** "The download page says restricted access. What do I do?"

**[Skill]**

If you've already authenticated through VPN or SSO and still see a restriction, the issue is likely account-level: Cambridge may require an individual account after institutional sign-in, or your session may have expired. Clear cookies, re-enter through the [proxy link](https://go.openathens.net/redirector/ucsd.edu?url=https%3A%2F%2Fhsus.cambridge.org%2FHSUSWeb%2FHSUSEntryServlet), and if it persists, [contact Library access support](https://library.ucsd.edu/help/access) - they can check entitlements on the Library's subscription.

---

**Test notes:** A-Z lookup ran in 0.47 ms. The access answer now pulls `access_notes` ("VPN Required Off Campus") directly from the database instead of being inferred from the URL pattern. A second resource, International Historical Statistics 1750-2010, surfaced alongside HSUS and could serve as an alternative if access fails. Response behavior is otherwise unchanged from the previous version.
