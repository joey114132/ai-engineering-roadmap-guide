---
name: pick-k-and-check
description: Use when clustering or reducing unlabeled data, to choose the number of groups or directions from the data and check the result.
---
# Pick k and check
1. Run k-means for k = 1 to 6 with several random starts each and keep the lowest total distance.
2. Plot distance against k and pick the bend. State that the bend is a judgement, not a proof.
3. Rerun the chosen k with other seeds. If the groups change, say so.
4. For PCA, print the variance share per direction and keep enough to reach the share you need.
5. Look at a plot of the groups before naming them.
Return the chosen k, the evidence for it and any seed that disagreed.
