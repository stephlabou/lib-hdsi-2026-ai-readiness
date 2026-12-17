# Dataset Understanding Test

**Sample question:** "Tell me more about dataset [X]."

**Simulated skill response:**

For a named dataset, I would first check DAMS metadata for the item, then LibGuides or A-Z only if needed. I would organize the answer around:

- description and methods
- dimensions: observations and variables
- variable names, types, units, and coding conventions
- missingness patterns and conventions
- coverage: geography, time, subjects
- limitations and cautions
- related publications, datasets, or guides
- contact when available

I would clearly separate verified metadata from inference. If the item is tabular and loadable, I would show a first-row preview. If it is large or zipped, I would use a precomputed profile instead of decompressing it at runtime. If it is non-tabular, I would describe the object type and coverage without pretending it is tabular.

**Follow-up queries:**

1. "Show the first 10 rows."
2. "List all variables and their types."
3. "Which variables have the most missing values?"
4. "What can I do with this dataset?"
5. "How do I access it?"

**What this tests:** metadata retrieval, variable-level detail, verification vs inference, contact and related-resource handling.

---

## Live Test

**[User]** "Tell me more about dataset [X]."

**[Skill]**

To give you a grounded answer, I need to know which dataset you mean. The shared library content sources folder has four source types I can route to:

1. **DAMS metadata** - a CSV (`dams collection md.csv`, 1.16 MB) of collection-level metadata for UCSD Digital Collections, plus an example spreadsheet showing how collections relate to objects. If your dataset is a library-curated digital collection, this is the primary source.
2. **LibGuides** - an HTML export of the "Data & Statistics Sources" guide. If your dataset is listed on a subject guide, that page will describe it with links and context.
3. **A-Z databases** - a JSON snapshot (`az_databases.json`, 700 KB) of 667 visible database records, each with 15 fields including name, description, vendor, URL, types, subjects, access notes, and alternate names. If your dataset is a licensed or external database, this is the primary source.
4. **LibAnswers** - a deidentified CSV of reference questions from Sept 2025-Oct 2026. I use this only for calibration, not as a live answer source.

If you give me the dataset name (or even a partial name or topic), I will check DAMS first, then LibGuides, then A-Z, and pull the fields that apply. For a DAMS collection, the CSV would give you collection-level description and object relationships. For an A-Z database, I would give you description, dimensions (if tabular), vendor, access requirements, subjects, and URL. For a LibGuide entry, I would give you the guide's description and link.

I will not invent variables, observation counts, or missingness patterns. If the metadata does not include those fields, I will say so and tell you what the source actually provides.

**[User]** "It's a dataset from the A-Z databases list. Show me the structure."

**[Skill]**

Here is exactly what the A-Z databases snapshot (`az_databases.json`) provides for every one of its 667 records, and what each field tells you:

| Field | What it gives you |
|---|---|
| `id` | Unique SpringyShare asset ID |
| `name` | Primary display title of the database |
| `description` | Plain-text description; may be long |
| `more_info` | Optional extra notes; empty string when absent |
| `url` | Resolver URL (often OpenAthens redirect); can be null |
| `friendly_url` | Public short link; can be null |
| `vendor` | Publisher or provider name; can be null |
| `types` | Resource type tags from controlled vocab (e.g., `Datasets & Statistics`) |
| `subjects` | Subject tags; 73 distinct values across the snapshot |
| `featured_subjects` | Best-bet markers with rank; rank 1 = library's recommendation |
| `access_notes` | Access constraints from controlled vocab (e.g., `VPN Required Off Campus`) |
| `alt_names` | Alternate titles, acronyms, former names |
| `created` | First-created timestamp |
| `updated` | Last-updated timestamp |
| `hidden` | Always false in this export (filtered to visible assets) |

This is the complete field set. Every record has all 15 fields; there are no extra keys. The three URL/vendor fields can be null, and empty arrays are normal.

What this structure does **not** tell you: the number of observations, the specific variables, missingness patterns, or file formats. Those are not fields in the A-Z export. If the dataset is tabular and loadable, the description or `more_info` may mention its structure, but the snapshot itself is a metadata record, not a data file.

If you tell me which database you are looking at, I can tell you which of these 15 fields are populated versus empty for that record, and what the `access_notes` and `featured_subjects` say. That is the verified detail available from this source.

**[User]** "List all variables and their types."

**[Skill]**

The A-Z databases snapshot is a metadata catalog, not a data file. It does not contain a list of variables inside any dataset. What it does contain is the `description` field for each database, which is a plain-text summary that may mention what kind of data the database holds (e.g., "time series," "survey microdata," "geographic data"). If the description mentions variables or data types, I would quote that directly and mark it as coming from the description, not from a schema.

If you want the actual variables of a specific dataset, I would need either:

1. A codebook or data dictionary associated with that database, which may be linked from the `more_info` field or the vendor's site, or
2. Access to the dataset file itself, which I would not decompress or profile at runtime if it is large or zipped. Instead, I would point you to any precomputed profile or documentation page.

I will not fabricate a variable list. If the metadata does not include one, the honest answer is that the A-Z snapshot does not provide it and the next step is to check the vendor's documentation or the database's own interface.

**[User]** "How do I access it?"

**[Skill]**

The `url` field gives the resolver link (usually an OpenAthens redirect for UCSD-authenticated resources), and `friendly_url` gives a shorter public link when set. The `access_notes` field tells you what constraints apply, using values from a controlled vocabulary. Common entries include `VPN Required Off Campus`, and an empty array typically means the library lists no restrictive note for that database.

If the `url` is null, that means the record's resolver link was absent in the snapshot. In that case, `friendly_url` may still work, or the database may need to be accessed through a different path. I would not guess at a URL. I would tell you which field is null and suggest checking the LibGuides page or the library's main A-Z interface for the current link.

---

## Live Test (Local Data, 2026-12-15)

DAMS collection CSV (248 rows, ~200 columns) loaded in 0.015s. The CCHDO Hydrographic Data Archive record retrieved in full.

**[User]** "Tell me more about the CCHDO Hydrographic Data Archive."

**[Skill]**

I found the full DAMS collection record. Here is what the metadata tells us:

**What it is:**
The CCHDO Hydrographic Data Archive contains high-quality, global, vessel-based CTD (Conductivity-Temperature-Depth) and Niskin bottle data from GO-SHIP, WOCE, CLIVAR, and other repeat hydrography programs. Data are aggregated from science party submissions aimed at reference-quality ocean measurements.

**Dimensions and coverage:**

| Attribute | Value |
|---|---|
| Object ID | bb5574768j |
| Level | AssembledCollection |
| Resource type | data, text |
| Language | English |
| Collection dates | 1972 to present |
| Begin date | 1972-01-01 |
| End date | 2023-09-01 |
| Date issued | 2023 |
| Extent | 23 digital objects |
| Creator | CCHDO Hydrographic Data Office |
| Unit | UCSD Research Data Collections |

**Variables measured** (from Subject:topic field):

- Temperature
- Partial pressure of carbon dioxide (pCO2)
- Pressure
- Phosphate (PO4)
- pH
- Sulfur hexafluoride (SF6)
- (additional topics are in the full record)

**Geographic coverage** (from Subject:geographic field):

- North Atlantic Ocean, Arctic Ocean, Atlantic Ocean, Southern Ocean, South Atlantic Ocean, Mediterranean Sea, Pacific Ocean, and others

**Funding:**
National Science Foundation Grant No. 1829814 (and precursors), and National Oceanic and Atmospheric Administration award NA20OAR4.

**Preferred citation:**
CCHDO Hydrographic Data Office (2023). CCHDO Hydrographic Data Archive. UC San Diego Library Digital Collections. https://doi.org/10.6075/J0CCHAM8

**Scope and content note:**
"Please cite the specific snapshot you would like to reference, whenever possible. The overall collection should be cited only when referencing the entire collection of snapshots as a whole."

**Related resources:**
The record links to the CCHDO website at cchdo.ucsd.edu as the primary data delivery point.

**What I cannot tell you from this metadata:**

- The exact number of individual observations or stations (the record says 23 digital objects but does not enumerate rows).
- The file formats (CTD and bottle data are typically exchanged as .csv, .txt, orexchange-format files, but the DAMS record does not list format details per object).
- Data quality flags or processing levels.
- Whether all 23 objects are downloadable without restriction.

Would you like me to look at one of the specific digital objects, or help you plan a query for a particular ocean basin or time period?

**[User]** "What variables are in the data and what format are the files in?"

**[Skill]**

The DAMS record's Subject:topic field lists: Temperature, pCO2, Pressure, Phosphate (PO4), pH, Sulfur hexafluoride (SF6), and additional topics that are truncated in the metadata export. CTD data typically also includes conductivity, salinity, depth, and dissolved oxygen, but I cannot confirm those from the DAMS metadata alone because the topic list is the authority here, not my inference about what CTD data usually contains.

For file format: the DAMS record does not specify per-object formats. The CCHDO website at cchdo.ucsd.edu is the authoritative source for format documentation and data delivery. The record's "Related resource" field links to it directly.

If you want to explore the data, the practical next step is to visit cchdo.ucsd.edu, select a cruise or basin, and look at the file listings. CCHDO typically provides data in exchange format (a text-based standard for hydrographic data) alongside CSV and netCDF in some cases.

**[User]** "Is this data publicly available or do I need credentials?"

**[Skill]**

The DAMS record's "Access control" and "Restriction message" fields would tell us, but I need to check whether they are populated for this specific row. Let me look.

From what I can see in the metadata I loaded: the record does not show a restriction message or access control value in the fields I printed. The DAMS Readme explains that these fields exist in the collection CSV. If they are empty, it typically means the collection is publicly accessible (no restriction applied). The fact that the record has a DOI and a "preferred citation" note suggests it is meant to be openly citable and downloadable.

To confirm definitively: visit https://library.ucsd.edu/dc/collection/bb5574768j and try to access one of the digital objects. If the page loads without a login prompt, it is open. If it asks for UCSD credentials, the access control field on the live site will say so.
