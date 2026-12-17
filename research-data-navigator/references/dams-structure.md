# UC San Diego Research Data Collections: DAMS Content Structure

This document describes how the Research Data Collections metadata is organized, how the export files fit together, and how to resolve any record from a spreadsheet row to its public web page. All relationships below were verified against the export files in the grounding folder, not assumed from documentation. Record counts vary by snapshot; query the database for current numbers.

## Export files

The DAMS export consists of three spreadsheets plus a README:

| File | Contents |
|---|---|
| `dams collection md.csv` | Every collection-level record for the RDCP unit |
| `dams object md vol *.csv` | One continuous export of objects, split into volumes |
| `collection to object relationship example.xlsx` | A single-collection exemplar of the object schema |

The volumes are splits of one export, not separate datasets. To search the full object set, read every volume and treat them as one table.

The export tool writes only columns that contain at least one value in the exported set. Column sets therefore differ between the collection file, the object files, and the exemplar spreadsheet. Never assume a column exists in every file; check headers per file.

## Collection hierarchy

The collection file contains four record levels, distinguished by the `Level` column:

| Level | Role |
|---|---|
| `Unit` | The RDCP unit container itself (ARK `bb6827300d`). Not a browsable collection; exclude from user-facing results. |
| `AssembledCollection` | Top-level curated collections. The primary user-facing entry point. |
| `ProvenanceCollection` | Organic collections, usually tied to a research program or deposit. Also user-facing. |
| `ProvenanceCollectionPart` | Sub-collections nested inside a `ProvenanceCollection`. |

Nesting is expressed through the `collection(s)` column, whose value has the form `Parent Title @ Parent ARK`:

- A `ProvenanceCollectionPart` row's `collection(s)` points to its parent `ProvenanceCollection`.
- `AssembledCollection` and `ProvenanceCollection` rows normally have an empty `collection(s)` field. Occasional non-empty values in these rows are cross-references between collections, not parentage; there are a handful of such cross-links in the current export.
- Every collection row carries `unit` = `UCSD Research Data Collections @ bb6827300d`, confirming that every collection record belongs to the RDCP unit.

For user-facing results, treat `AssembledCollection` and `ProvenanceCollection` as the collection level, and treat `ProvenanceCollectionPart` as a subdivision of its parent rather than a standalone collection.

Beyond that, ignore the assembled-versus-provenance distinction entirely. It reflects an internal curation workflow, carries no functional difference for search or response purposes, and should not influence how records are queried or presented. Treat every `AssembledCollection` and `ProvenanceCollection` as simply a collection.

## Object hierarchy

The object volumes contain three record levels, also distinguished by `Level`:

| Level | ID format | Description |
|---|---|---|
| `Object` | `bbXXXXXXXX` | The logical dataset or item. Carries descriptive metadata and rights. |
| `Component` | `bbXXXXXXXX/n` | A file or file group belonging to the object. Carries `File name` and `File use`. |
| `Sub-component` | `bbXXXXXXXX/n` | A file within the object at the same ID depth as components. |

Two structural facts are easy to get wrong and were verified directly:

1. **Components and sub-components attach directly to the Object.** The `/n` suffix does not build a deeper tree. In the current export there are no IDs with more than one slash and no sub-component whose parent is a component. To a machine, the two levels are functionally identical.

   The distinction exists only visually on the website: sub-components are indented beneath their parent component in the file list, and the list order encodes that parentage. The tabular export flattens this structure and provides no column that identifies a sub-component's parent component, so the grouping cannot be reconstructed from the export alone. When comparing a tabular extract to the web display, use the on-page indentation and ordering to see which sub-component belongs to which component; do not expect the spreadsheet to carry that relationship.
2. **Only Object rows link to collections.** The `collection(s)` column is populated on `Object` rows (e.g., `Scripps CO2 Program Data @ bb3381541w`) and empty on components and sub-components. Collection membership is therefore inherited downward through the object ID, not restated per file.

## Join mechanics

To move between levels, use these deterministic joins:

- **Object to collection:** parse the ARK after `@` in the object row's `collection(s)` field and match it against a collection row's `Object Unique ID`. The title portion of `collection(s)` matches the collection's `Title`, but the ARK is the reliable key.
- **Component or sub-component to object:** strip the `/n` suffix from the child's `Object Unique ID` to get the parent object's ARK.
- **ProvenanceCollectionPart to its parent collection:** parse the ARK after `@` in the part row's `collection(s)` field.
- **Volumes to one table:** concatenate all ten object volumes; the schema is consistent for shared columns, and file-level headers may vary.

Handle one known dangling reference gracefully: object volume 1 references collection ARK `bb4404992g`, which is absent from the collection file. When joining, treat unmatched collection references as unresolved rather than dropping the object row.

## Schema notes

- **`File name` and `File use`** are populated on components and sub-components and describe the actual data files (e.g., `Archive_monthlyMLO_2024-11-13.zip` with file use `data-service`). For file-level queries ("what files does this dataset contain?"), return components with these two fields.
- **`Public Source Download`** pertains only to image and video files. TRUE means the full-resolution file is publicly downloadable. For RDC records, every populated value is TRUE, and the field is not displayed on landing pages, so it conveys nothing useful for access decisions: ignore it. It is a flag, never a URL.
- **Rights fields** (`copyrightStatus`, `copyrightNote`, `license:licenseNote`, `license:licenseURI`, `rightsHolder*`) exist in the object files but not the collection file. Use object-level rights when discussing access conditions for specific files.
- **Administrative objects** carry titles of the form `Administrative object for: [collection name]` and hold deposit agreements and similar paperwork. They are accessible only to curators and are not research data. Object-level access restrictions of this kind are generally not captured in the metadata export, so the export cannot be trusted to reveal restricted objects in general; however, curator-only objects must be excluded from AI projects, and the administrative-object title convention is the one reliable filter available.
- **Identifiers:** the collection file has an `Identifier:ark` column; object files identify records through `Object Unique ID` and DOI columns (`Identifier:DOI`, `Identifier:doi`, `Identifier:EDM`, `Identifier:igsn`). Use `Object Unique ID` as the stable key everywhere.

## Spreadsheet to web mapping

Each ARK in `Object Unique ID` maps directly to a public URL on the DAMS website:

| Record level | Public URL pattern |
|---|---|
| Collection (Assembled or Provenance) | `https://library.ucsd.edu/dc/collection/{Object Unique ID}` |
| Object | `https://library.ucsd.edu/dc/object/{Object Unique ID}` |

This is how the spreadsheet rows correspond to the web pages users see at `https://library.ucsd.edu/dc/rdcp/collections`. A collection page lists its objects; an object page presents its components and sub-components as viewable or downloadable files. The spreadsheets are the metadata backbone of exactly that hierarchy: Unit > Collection > Object > Component/Sub-component.

**Download naming differs from metadata `File name`.** Component download URLs use the pattern `https://library.ucsd.edu/dc/object/{Object Unique ID}/{position}.ext/download` (for example, `/dc/object/bb9217084g/_1_1.xlsx/download`), and the served file is named `{Object Unique ID}_{position}.ext` (for example, `bb9217084g_1_1.xlsx`). The `File name` field in the export is the depositor's original file name, not the served name. When a user asks why a downloaded DAMS file has a different name, explain that both refer to the same file: the ARK identifies the object and the trailing numbers are the component's position in the object's file list.

When generating analysis code that reads a DAMS file, never hard-code a single file name. Use a candidate list that accepts both the depositor's original name and the served DAMS name (and common browser duplicates such as `name (1).ext`), and only download the file when no candidate exists locally. This prevents the most common failure mode when users have already downloaded the data themselves.

## Query patterns for file-level questions

- "What files are in dataset X?" Find the object ARK, then list components and sub-components whose parent ARK matches, with `File name`, `File use`, and the object's public URL.
- "What datasets are in collection X?" List objects whose `collection(s)` contains the collection's ARK, with title, description, and public URL.
- "Is this file publicly available?" Check the object page and its rights fields. The `Public Source Download` flag does not convey general file access and is not displayed on landing pages; do not use it for access decisions.
- "How big is collection X?" Count distinct object ARKs referencing the collection, and optionally count attached components.
