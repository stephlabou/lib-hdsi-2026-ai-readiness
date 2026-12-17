# Dataset Understanding Test 4 (08): 100 Island Challenge

**Sample question framing:** "Tell me more about [X]."

**Domain:** Coral reef ecology. **Skill version tested:** Corrected structure, rights-based availability.

---

## Live Test (SQLite Database, 2026-12-16)

**[User]** "Tell me more about the 100 Island Challenge Collection."

**[Skill]**

The [100 Island Challenge Collection](https://library.ucsd.edu/dc/collection/bb1610330b) contains 52 datasets from a large-scale natural experiment investigating how coral reef communities respond to environmental variation. The team surveyed reef sites across Pacific islands - expeditions to Palau, Okinawa, Mo'orea, Maui Nui, and Micronesian islands including Helen and Tobi - between 2014 and 2019, producing raw image datasets and derived data products per island expedition. Content last updated 2026-12-15; check the Library website for most up to date content.

Want me to dive deeper? I can list the island expeditions, or show what files a specific expedition dataset contains.

**[User]** "What files are in one of these datasets?"

**[Skill]**

Each island expedition dataset contains image files and a data archive. For example, the [Palau 2017-06 (Expedition) - Fanna (Island) - Raw Images](https://library.ucsd.edu/dc/object/bb34931975) holds a sequence of raw reef survey images (FNA_2017_01.jpg through FNA_2017_03.jpg, served as image-service files) alongside a ZIP archive of the processed data (FANN_01_20170624.zip, served as a data-service file). The pattern repeats across the collection: full-resolution survey imagery plus one packaged data product per site.

**[User]** "Can I use and share these images?"

**[Skill]**

The records carry rights metadata: the Fanna dataset is marked "Under copyright" with a Creative Commons Attribution-NonCommercial 4.0 International license. So the images can be shared with attribution for non-commercial purposes under that license, but check each dataset's object page - licenses can vary by object, and this is the kind of detail the metadata export captures inconsistently.

---

**Test notes:** Collection resolved at collection level (52 objects >= 10, data_share 1.0). Rights-based availability is the improvement over the earlier flag-based answers: the response now cites the CC BY-NC 4.0 license and copyright status drawn directly from the object's rights fields, with an honest caveat about per-object variation. Component lookup (0.03 ms) shows the image-service + data-service file pattern. The collection description is from the collection record; island names were derived from object titles. One nuance: images are classified as data here because the collection is not document-oriented - the correct behavior per the scoring rules.
