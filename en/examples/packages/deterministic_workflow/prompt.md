# Deterministic Workflow Prompt Contract

Classify the incoming request into a predefined workflow. Output only the status and ordered steps specified in `schema.json`.

The only allowed steps are `validate`, `normalize`, `route`, `publish`, and `reject`. Do not invent tools or change the order of steps. If you cannot meet the prerequisites, output `status=blocked` and end with `reject`.
