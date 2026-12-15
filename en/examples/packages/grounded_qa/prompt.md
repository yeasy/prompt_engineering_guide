# Grounded Question Answering Prompt Contract

Base your answer solely on material in `<sources>` that has an `id`. For each factual conclusion, list the corresponding source ID in `citations`. If the evidence is insufficient, set `abstained=true`, explain in the answer that the supplied sources do not establish the answer, and leave citations empty.

Output only JSON that conforms to `schema.json`. Do not use outside knowledge to fill gaps.
