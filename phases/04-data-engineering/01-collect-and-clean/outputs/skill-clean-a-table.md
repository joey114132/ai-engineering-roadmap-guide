---
name: clean-a-table
description: Use before modelling a new table or scraped dataset, to check collection rules and run named cleaning steps without hiding what changed.
---
# Clean a table
1. Before fetching anything, read the site's robots.txt and check each path. Skip disallowed paths, send a contact in the user agent, wait between requests.
2. Count rows, missing cells and distinct spellings per text column. Keep this as the "before" record.
3. Apply one rule per step, in this order: drop exact repeats, parse text to numbers, mark impossible values missing, give each name one spelling. A cell that cannot be read becomes missing, never 0.
4. Count again after every step and report what each step changed. A rise in missing values is expected, since problems that hid as text now show.
5. Run the cleaning twice. The second run must change nothing.
Return the before and after counts per step and the rule behind each change. Never delete rows silently.
