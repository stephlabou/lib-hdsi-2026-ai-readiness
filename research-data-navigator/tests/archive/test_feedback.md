# Feedback for live test portions

## 01-discovery.md

## Live Test section feedback
Not necessary to start by describing where has been searched. Assume user does not know, or need to know right away, distinction between DAMS, A-Z database list, and LibGuides. User is interested only in results, not internal library distinctions between data sources, unless they ask follow up questions related to where data was found. Assume users do not have access to the raw file-level information in Library Content Sources. The files here are used rather than querying the actual sources that users will have access to and should be directed to: A-Z Databases (https://ucsd.libguides.com/az/databases), LibGuides (https://ucsd.libguides.com/), and Library's Research Data Digital Collections (https://library.ucsd.edu/dc/rdcp/collections?f%5Btype_sim%5D%5B%5D=Collection&f%5Bunit_code_tesim%5D%5B%5D=rdcp&fq%5B%5D=unit_code_tesim%3Ardcp&sort=system_create_dtsi+desc).

Learn from the UC Library Search Skill (https://github.com/ucsdlib/dx-projects/tree/main/skills-and-tools/uc-library-search) how to come up with and return an overview for which terms were searched. Do not do only a literal keyword search; use semantic searching as appropriate. For instance, climate change in California would include fire, rain, wind, ocean coastal currents, changes in species distribution, and other environmental impacts, as well as social and human impacts. 

Do use the geographic information from the DAMS metadata to identify which objects and components would include a geographic range, if specified in quesiton.

There "Here is what I found" section is not helpful. Do not include in future. Do not include mentions to specific files or subfolders from the Library Content Sources folder; only interest is in actual content of each file, for instance each asset (item) in the A-Z json file; each component, object, or collection in any DAMS files; or each asset (URL and description) from the LibGuides files.

Instead of returning information about the high level metadata, return information about the data object itself. 

    For instance, for climate change in California, appropriate responses could include:

    There are several datasets from UC San Diego researchers related to climate change in California.

    For multiple decades of data about rain and winds in California: Cayan, Daniel; DeHaan, Laurel (2022). Data from: Autumn precipitation: the competition with Santa Ana winds in determining fire outcomes in southern California. UC San Diego Library Digital Collections. https://doi.org/10.6075/J0CV4HX9

    For abnormal California precipitation: Poulsen, Cody D., Clemesha, Rachel E. S., Howard, Ian M., Gershunov, Alexander, Dettinger, Micheal D., Zhang, Zhenhai, Luna-Niño, Rosa, Stahle, David W., Ralph, F. Martin (2025). Data from: The 1991 California "Miracle March": Precipitation Myth or Miracle?. UC San Diego Library Digital Collections. https://doi.org/10.6075/J0DR2VRQ

    For other data sources, check the Library's guide for environment, climate, and energy. This guide includes links to climate data sources such as data.gov and climate.gov, which could be filtered to California.

For each returned source, remember to sumarize the description to a brief blurb and link out to primary related manuscript if available.

### Live Test (Local Data, 2026-12-15) section feedback

Do not assume or respond with "searched all three grounding sources". Assume users will have access to and should be directed to: A-Z Databases (https://ucsd.libguides.com/az/databases), LibGuides (https://ucsd.libguides.com/), and Library's Research Data Digital Collections (https://library.ucsd.edu/dc/rdcp/collections?f%5Btype_sim%5D%5B%5D=Collection&f%5Bunit_code_tesim%5D%5B%5D=rdcp&fq%5B%5D=unit_code_tesim%3Ardcp&sort=system_create_dtsi+desc). Users do not have access to the raw content you do. 

For records matching, reorder to first return matching content from the DAMS, then A-Z databases, then any relevant content from LibGuides.

Do not include number of rows that mention term (DAMS) or number of record matches (A-Z list). Do always return the date of the snapshot. Frame response as "Content last updated [date]; check Library website for most up to date content." Do include (SSO login) for any resource with `go.openathens.net` in the URL field.

For returned matches in A-Z list and DAMS, always include a link to resource. For example, CCHDO Hydrographic Data Archive should be [CCHDO Hydrographic Data Archive](https://library.ucsd.edu/dc/collection/bb5574768j). 

For DAMS results, call these "UC San Diego Research Data Collections" when responding to users. Include link to collections as [UC San Diego Research Data Collections](https://library.ucsd.edu/dc).

For LibGuides, rather than responding "The guide has a dedicated **"Climate Data & Statistics"** section in its navigation." say instead "The [Library's guide to Data & Statistics sources](https://ucsd.libguides.com/data-statistics) has a section for [environment, climate, & energy](https://ucsd.libguides.com/data-statistics/environmental) and for [San Diego & California](https://ucsd.libguides.com/data-statistics/sandiego). 

Keep identified sections to top level pages and tabs, not individual boxes. Do include links to specific assets (links + descriptions, verbatim) as appropriate. For instance:

[Climate.gov](https://www.climate.gov/maps-data)
Includes data and maps about: average monthly temperature, monthly temperature outlook, drought monitor, severe weather, and more

[Data.CA.Gov](https://data.ca.gov/)
Includes links to numeric and geographic data covering a variety of topics including demography, health statistics, state contracts, traffic records. Statistics and data sets are available from state agencies and links are provided to other data sources - local, federal and other sources.

Note that the description for data.ca.gov did not explictly mention climate; however, when in doubt, try to access the actual website linked and summarize data included on site, compared to user query.

Do not include the section "What I would recommend for 'climate change in California'"; keep response to list of potential matches from databases, research data collections, or library guide to resources.

For top 5 databases in A-Z list, do not assume user would specify databases as being from A-Z list. For these responses, for 'Access' column, if no entry in A-Z json for that field, do also include "licensed resource" if URL in A-Z json has `openathens` in URL field. Do include direct user-clickable URLs in Name field, for example [Web of Science](https://go.openathens.net/redirector/ucsd.edu?url=https%3A%2F%2Fwww.webofscience.com%2Fwos%2Fwoscc%2Fbasic-search). 

When asked about open access, assume anything with `openathens` somewhere in the URL is a library-licensed resource requiring single sign on (SSO) to access. Keep language about DAMS items ("library-curated research data with DOIs and are publicly accessible through UC San Diego Library Digital Collections") but do not refer to it as the DAMS. 

Remove and do not use in the future extraneous adverbs like 'genuinely', 'honestly', 'really', 'seriously', etc. 