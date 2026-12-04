---
name: lora-and-quantization-check
description: Use when you plan to fine-tune an open-weight model with LoRA, choose a quantization level, or see quality drop after quantizing a model.
---

# LoRA and quantization check

1. Check the license on the model card before you train or ship an open-weight model.
2. For LoRA, compute trained numbers as 2 times width times rank per layer and compare with the full layer. Pick the rank from how complex the change is; a rank too low plateaus.
3. For quantization, estimate memory as weights times bits divided by 8. Look for outlier weights first, because one huge value coarsens a whole tensor.
4. Prefer a separate step per block of weights over one step per tensor. Measure error or task score before and after.
5. Say which numbers you computed and which came from the model card.

Return the trained-number ratio, the memory per bit width and the outlier finding. Never claim a quality loss you did not measure.
