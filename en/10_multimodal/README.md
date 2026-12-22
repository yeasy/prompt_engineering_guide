# Chapter 10: Multimodal Prompt Engineering

Giving an invoice, a recording, or a meeting video directly to a model saves someone from describing it by hand. It also raises new questions. The model may actually receive a downscaled image, one video frame per second, or a transcript with a few words wrong. When an answer is wrong, you first need to know whether the model misread the image, misheard the audio, or reasoned badly.

One question runs through this chapter: what did the model actually see and hear, and how can the prompt make it cite its evidence and admit what it can't make out? The first three sections cover what each type of input can do, its limits, and how to write prompts for it. The next two look at what to do when several sources support or contradict each other.

## Chapter Map

- [10.1 Overview of Multimodal Models](10.1_multimodal_overview.md): Which inputs the major models accept, and four principles for multimodal prompts.
- [10.2 Image Understanding and Visual Prompting](10.2_image_prompting.md): Prompts for description, question answering, analysis, and extraction, with notes on coordinates, charts, and PDFs.
- [10.3 Audio and Video Processing](10.3_audio_video.md): Which models can listen and watch directly, and how to sample and segment long videos.
- [10.4 Cross-Modal Reasoning and Fusion](10.4_cross_modal_reasoning.md): Checking images, text, and recordings against each other, and instructions hidden in the material.
- [10.5 Advanced Multimodal Prompt Engineering: Combining Text, Images, Audio, and Video](10.5_multimodal_prompting_advanced.md): Estimating image usage, working with transcripts, resolving conflicts, and choosing a model.
- [10.6 Hands-On Exercises](10.6_practice.md): Four exercises with points to check.
- [Chapter Summary](summary.md)
