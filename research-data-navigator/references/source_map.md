# UCSD Library Source Map

The skill queries `data/library_content.sqlite`, rebuilt from the latest snapshot by `build_database.py`. Use this map only when refreshing data or when a task needs the raw exports.

## Refresh workflow

1. Run `refresh_data.ps1` from the skill root: it downloads the shared Drive folder into `data/Library Content Sources-YYYYMMDD/` (date-stamped), flattens gdown nesting, and removes zip archives.
2. Run `python build_database.py` to rebuild `data/library_content.sqlite` from the most recent date-stamped folder.
3. Treat every source as a point-in-time snapshot; read the snapshot date from `db_metadata` when it affects an answer. Do not modify any Drive content.

## Raw export fallback

Origin: `Library Content Sources` - https://drive.google.com/drive/folders/1J1twiIPc3HPAPSfEEbOSwz3_T31MED2_

The snapshot folder contains the grounding exports for DAMS metadata, LibGuides, A-Z databases, and a deidentified LibAnswers corpus. Each subfolder carries its own Readme or data dictionary. Search only within that folder, route to the source type that best fits the request, and do not cite or surface details from any other Drive content.
