# Structured Extraction Prompt Contract

Extract invoice information from `<document>`. Output only a JSON object that conforms to `schema.json`.

Rules:

1. Include all four fields: `vendor`, `invoice_id`, `currency`, and `total`.
2. Do not infer missing values. If the input lacks a field, the caller should mark the case as failed.
3. `total` must be a number. The only allowed values for `currency` are `CNY`, `USD`, and `EUR`.
4. Do not output Markdown, explanations, or fields outside the schema.

Input template:

```text
<document>
{{input}}
</document>
```
