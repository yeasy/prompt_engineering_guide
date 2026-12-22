## Chapter Summary

<!-- volatile-ref: openai-gpt-5.6 -->
<!-- volatile-ref: anthropic-sonnet-5 -->
<!-- volatile-ref: google-gemini-models -->

This chapter examined prompts for visual and audio tasks across models including the GPT-6 and GPT-5.6 families, Gemini 3.8 Flash / Gemini 3.1 Pro Preview, and Claude Opus 5.6. Effective multimodal prompts specify which features to examine and how they relate to the written instructions.

### Key Concepts

- **Multimodal alignment**: A model’s ability to map unstructured signals, such as image pixels and audio spectra, to the meaning of text.
- **Spatial and temporal anchors**: Coordinates, region descriptions, or timestamps in a prompt that precisely identify specific parts of the source media.
- **Visual hallucination**: A model “sees” information that is absent because it misses small objects, makes optical character recognition (OCR) errors, or draws unwarranted associations.

### Key Takeaways

1. **Capabilities and limitations of multimodal models**
   - Native multimodal models integrate multiple modalities within their architecture, replacing separate stages for interpreting images and generating text. Supported input modalities vary by model. Some models lack audio or video input support.
   - Models generally perform well at OCR and structured data extraction from documents, tables, and charts. They still struggle with pixel-level measurement and localization, recognition of tiny or blurry text, and diagnostic interpretation of specialized images.

2. **Prompting strategies for image analysis**
   - Direct attention to a region: Use spatial descriptions such as “upper left corner” or “center,” or mark key regions with text, arrows, or color. Some platforms let you pass bounding boxes through an API.
   - Multistep reasoning: Ask the model to follow the sequence `Observe -> Describe local features -> Relate them to the context -> Draw a conclusion`, much like multimodal chain-of-thought (CoT) prompting.
   - Emphasize key features: Increase contrast and highlight object boundaries to make key features easier for the model to recognize.

3. **Preprocessing long videos and audio recordings**
   - Because of underlying technical limitations, most models analyze long videos by sampling frames.
   - Extract keyframes, remove redundant frames, and transcribe audio outside the model. Then feed the combined inputs to the model for processing.

4. **Design principles for reducing hallucinations**
   - Always give the model the option to say that the content is unclear. For example, “If the image resolution is too low to read the license plate number, simply answer ‘Unreadable.’”
   - Avoid strongly leading, closed-ended questions such as “The cat in the picture is standing, right?” Use an open-ended prompt such as “Describe whether there are any animals in the image and what they’re doing.”

### Practical Checklist

- [ ] Have you used region descriptions or annotations to direct the model’s attention to the area it needs to analyze?
- [ ] If you need precise coordinates or structured table data, have you incorporated conventional OCR and layout analysis tools?
- [ ] Is the prompt open-ended enough to avoid misleading the model as it interprets the image?
- [ ] When comparing multiple images, have you numbered them clearly (Image 1, Image 2) and referred to them precisely in the instructions?

### Further Reading

#### 10.1 Advances in Multimodal Foundation Models

- [GPT-4V(ision) System Card](https://cdn.openai.com/papers/GPTV_System_Card.pdf) - OpenAI’s official technical report on its vision model
- [Gemini 1.5 Technical Report](https://storage.googleapis.com/deepmind-media/gemini/gemini_v1_5_report.pdf) - The official Gemini technical report

#### 10.2 Multimodal Prompting Guides

- [Anthropic Vision Guide](https://platform.claude.com/docs/en/build-with-claude/vision) - Anthropic’s official best practices for vision prompts in Claude
- [OpenAI Vision API](https://developers.openai.com/api/docs/guides/images-vision) - OpenAI’s guide to image processing

### Coming Up Next

Security becomes critical when language models automate work involving sensitive business rules. [Chapter 11](../11_safety_reliability/README.md) examines common vulnerabilities, including prompt injection, and how to defend against them.

---

[Next Chapter: Security and Reliability →](../11_safety_reliability/README.md)
---

> 📝 **Found an error or have a suggestion?** Please open an [issue](https://github.com/yeasy/prompt_engineering_guide/issues) or submit a [PR](https://github.com/yeasy/prompt_engineering_guide/pulls).
