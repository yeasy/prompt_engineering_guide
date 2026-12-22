## Chapter Summary

<!-- volatile-ref: openai-gpt-5.6 -->
<!-- volatile-ref: anthropic-sonnet-5 -->
<!-- volatile-ref: google-gemini-models -->

**A multimodal prompt must first make sure the model can see and hear the material clearly. Then ask it to cite evidence, and let it answer “cannot determine.”**

- **Models and inputs (10.1)**: Supported inputs differ by model. GPT-6.3 Astra and Gemini 3.8 Flash can analyze recordings directly, while the GPT-5.6 family and Claude Opus 5.6 accept only text and images.
- **Images (10.2)**: Ask specific questions and say how to represent missing values. Check counts, coordinates, and values estimated from charts.
- **Audio and video (10.3)**: Ask for timestamps. The token budget determines the sampling interval, and anything between two frames may be missed.
- **Cross-modal reasoning (10.4)**: Number the material, and read each source before comparing them. Agreement doesn't prove that content is true, and text in images or recordings may be an injected instruction.
- **Advanced practice (10.5)**: Estimate image usage first, keep times and speakers in transcripts, explain how conflicts were resolved, and choose a model on your own samples.
- **Exercises (10.6)**: Prepare known answers before you compare prompts.

---

[Next Chapter: Safety and Reliability →](../11_safety_reliability/README.md)
