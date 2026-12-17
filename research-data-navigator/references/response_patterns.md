# Response Patterns

Use these shapes when the task is not self-evident from the user's request. Keep the first answer short and expand only when asked.

Follow the mandatory link-integrity rule in SKILL.md (Result formatting): cite only links pulled from a live database query in the current turn, and run the link checker before finalizing.

## Discovery

For "Is there data about X?", return 3-5 relevant items by default. For each, include title, one-line description, direct link, and why it matches. A highlights table can carry columns such as description/methods, license and use restrictions, related resources, primary related publication, and technical notes summary. Offer a "dive deeper" path.

For Research Data Collections and A-Z results, apply the ranking and granularity rules defined in SKILL.md (Result ranking): collection-level responses for large collections, object-level responses otherwise, data-over-documents prioritization, tier deduplication, component thresholds, and A-Z "Datasets & Statistics" tag priority.

If a source has no relevant items, say so plainly instead of padding results. Distinguish "not in library collections," "not found anywhere," and "does not exist."

## Dataset understanding

For "Tell me more about X?", organize the response around what is known from metadata and what is inferred:

- description and methods
- dimensions: observations and variables
- variable names, types, units, and coding conventions
- missingness patterns and conventions
- coverage: geography, time, subjects
- limitations and cautions
- related publications, datasets, or guides
- contact when available

Show a first-row preview when a tabular file is loadable. For large or zipped files, use precomputed profiles rather than decompressing at runtime. For non-tabular data, explain the object type, coverage, and possible analyses; do not pretend all data is tabular.

## Fit and comparison

For "What can I do with X?" or "Can this support my question?", state what the data can and cannot support. Suggest analyses, modalities, and research questions appropriate to the data's structure and provenance.

For "Compare X and Y?", use a side-by-side table covering variables, observations, coverage, time range, methods, limitations, and merge feasibility. Recommend the better fit with justification. Flag definitional or methodological differences that make comparison unreliable. Label cleaning requirements as estimates when they are not directly measured.

## Analysis

For "Help me analyze X?", clarify the goal only when needed. Then:

- inspect dimensions, dtypes, unique counts, and missingness
- compute requested summary statistics, value counts, or group summaries
- apply stated filters and show previews
- create simple, clearly labeled visualizations when asked
- generate code the user can run and reproduce the result

Default to Python/pandas; switch language only on request. Keep in-tool analysis brief and remind the user that the tool is primarily for locating data. Interpret results descriptively and never present correlation as causation.

## Access and alternatives

For "How do I access X?", give the dataset or database page, a download page when available, the platform, what it is, and why the user is being sent there. State access requirements such as open, UCSD authentication, VPN, license, or restricted access, using DAMS access control and A-Z access notes. List available file formats and recommend formats suited to the use case.

For "I can't find anything?", offer refined keywords, related topics, relevant LibGuides, A-Z database best bets, external repositories, access-request guidance, and library research support. When the skill's limits are reached, hand off to UCSD Library research support or subject specialists rather than guessing.

## Persona-aware depth

- Limited domain knowledge: plain language, short steps, explain terms, show previews, avoid jargon, and suggest a next step.
- Intermediate user: concrete feasibility answers, variable-level detail, and code.
- Advanced or expert user: richer metadata, provenance, coverage, limitations, related publications, and contacts.
- Urgent user: one recommended dataset with justification, then offer deeper exploration.
