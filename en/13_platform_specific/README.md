# Chapter 13: Platform-Specific Strategies

A prompt that works well on one model can fail outright on another platform, or it can return an answer as usual without behaving the way you expect. Outright failures often come from something the platform doesn't support, such as prefill on current Claude models. The second kind is harder to spot. An open-source model may be running with the wrong chat template, or Gemini may be ignoring your `temperature` setting.

The methods in earlier chapters apply to every platform. This chapter covers only the differences: where the rules go, how to control reasoning and output format, how to tell whether a response is usable, and which older techniques no longer work.

## Chapter Map

- [13.1 Best Practices for the OpenAI GPT Family](13.1_openai_gpt.md): Developer messages, reasoning effort, Structured Outputs, and shortening old prompts.
- [13.2 Prompting Techniques for Anthropic Claude](13.2_anthropic_claude.md): XML tags, alternatives to prefill, adaptive thinking, and long documents.
- [13.3 Google Gemini Prompting Strategies](13.3_google_gemini.md): Multimodal input, media resolution, long contexts, and search citations.
- [13.4 Adapting Prompts for Open-Source Models](13.4_open_source.md): Chat templates, thinking controls, sampling parameters, and local deployment.
- [13.5 Cross-Model Prompting Strategies](13.5_cross_platform_strategy.md): A table of API differences, and adapters that preserve them.
- [13.6 Hands-On Exercises](13.6_practice.md): Three migration exercises with sample answers.
- [Chapter Summary](summary.md)
