---
name: token-budget-for-media
description: Use when you must estimate how many tokens a sound clip, image or video will cost a model, or why a multimodal prompt is slow or expensive.
---

# Token budget for media

1. For an image, count patches: (height / patch) times (width / patch). For video, multiply by frames and divide by how many frames a patch spans.
2. For sound, count slices: 1 + floor((samples - window) / hop). Use the target model's own feature extractor settings, not these toy numbers.
3. Add the pieces from every input into one sequence length n, then compute n squared as the rough attention cost.
4. Halving n quarters the attention cost, so shrink the number of frames or the image size before anything else.
5. Say which numbers you computed and which you read from the model's documentation.

Return the token count per input, the total and the largest contributor.
