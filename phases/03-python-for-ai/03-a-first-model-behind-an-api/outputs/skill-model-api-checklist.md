---
name: model-api-checklist
description: Use when putting a trained model behind an HTTP endpoint, reviewing one, or debugging a 500 error that comes from unexpected request input.
---

# Model API checklist

1. Validate every field before the model sees it: present, right type, finite, in range. Reject booleans where numbers are expected.
2. Return 422 with a message that names the field. Reserve 500 for real bugs, and never let bad input raise through the model.
3. Load the model once at startup and keep it read-only. Do not retrain or write files while serving requests.
4. Keep the model file format simple and versioned (weights, bias, feature order), and check the feature order matches training.
5. Test the endpoint with good requests and one bad request for each rule, with the model call and the web layer tested separately.

Return the checks that exist, the ones missing, and a bad request that slips through. Never log full request bodies that may hold personal data.
