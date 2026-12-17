# Expert Review Needed

Items in this document mark places where skill behavior or wording needs review by library subject experts before it is treated as settled guidance. Each entry says what is currently documented or observed, why expert review is needed, and what a reviewer should confirm. Resolve entries by updating the relevant skill file and removing the entry here.

## DAMS download file naming

The download-naming explanation in `references/dams-structure.md` (see "Spreadsheet to web mapping") states that DAMS serves files as `{Object Unique ID}_{position}.ext` while the metadata `File name` field holds the depositor's original name. This was verified against one live object page in December 2026; it has not been confirmed across DAMS as a whole. A reviewer should confirm the convention holds generally and that the recommended user-facing explanation (both names refer to the same file; the ARK identifies the object and the trailing numbers are the component's position) is acceptable phrasing.

## Best-bet examples for common topics

The skill's discovery responses currently rely on generic ranking rules (data-likeness, collection size, tag priority). For common or high-traffic topics, structured best bets - a curated, reviewed mapping of topic areas to specific recommended DAMS collections or objects - would make top results more predictable and authoritative than ranking alone. Needed: examples of best bets for a starter set of common topics (decided by library staff), with the collection or object ARK, the topic or query phrasing it should trigger on, and a one-line reason. Once provided, these can be added to the skill as a curated overrides layer.

## Generated-code file-name handling

`references/dams-structure.md` now instructs that generated analysis code use a candidate-list pattern for DAMS file names (depositor's original name, served `{ark}_{position}.ext` name, and common browser duplicates) rather than hard-coding one name. This pattern was adopted after live testing showed users' downloaded copies are served under the DAMS name while the skill quotes the metadata name. Needed: expert review to confirm this is the right default for all library-generated code - including whether curators prefer code to normalize the file name after download, and whether the pattern should extend to other library download systems beyond DAMS.

## "No content found" response language

When a query matches nothing, the skill distinguishes "not in library collections," "not found anywhere," and "does not exist," but there is no sample language for saying this well, and some disciplines are structurally less likely to have DAMS holdings (for example, humanities text corpora, most social-science survey data, clinical data). Needed: sample wording per discipline group for explaining that a topic is unlikely to be in Research Data Collections, what the skill searched, and where to go next (A-Z databases, LibGuides, subject specialist). Expert review should confirm the phrasing is accurate and does not overpromise what other library sources hold.

## "Content last updated" phrasing

Responses currently append a snapshot date line ("Content last updated [date]; check the Library website for most up to date content."). The exact wording, its placement, and whether the date should read as a snapshot date rather than a content-update date need review so users are not misled about how fresh the underlying data is. A reviewer should confirm the phrasing and decide whether it belongs on every response or only when results may be time-sensitive.

## Closing follow-up offers

Observed during live testing: most responses end by suggesting a follow-up question ("Want me to...?"). This is useful for exploration but reads as formulaic when it appears on every response, including ones that fully answer the question. Needed: guidance from library experts or UX review on when a closing offer is appropriate (for example, discovery and analysis responses) versus when a response should end cleanly (for example, direct factual answers), so the skill can vary its endings appropriately.

## Welcome message wording

The skill now opens the first response of each session with a one-sentence welcome stating that the tool helps surface and discover research data resources from the UC San Diego Library. The intent is that users immediately understand the tool's purpose before asking a question. Needed: expert review of the exact wording - confirm the scope statement ("surface and discover research data resources") matches how the Library wants the tool positioned, whether it should name the Library explicitly, and whether the welcome should appear only on the first response or be phrased to remain true for returning users given that the skill retains no memory between sessions.

## Hosted deployment data strategy

The skill currently assumes the SQLite database (`data/library_content.sqlite`) exists alongside the skill files, refreshed locally by `refresh_data.ps1` (a step the README marks as removable). For hosted deployment this is an open infrastructure decision: how the monthly snapshot reaches the deployment environment (manual upload, shared file share, scheduled download, or build pipeline), where the database lives relative to the skill, who owns refreshing it, and whether the raw snapshot folder is needed at deployment time or only the built database. Needed: a decision from library IT/experts on the hosted data path and refresh ownership. This decision determines whether `refresh_data.ps1` survives as a permanent component, becomes a scheduled job, or is retired in favor of a distribution mechanism, and it should also settle whether stale-snapshot handling (the "content last updated" date) needs an automated warning when the database is older than a set threshold.
