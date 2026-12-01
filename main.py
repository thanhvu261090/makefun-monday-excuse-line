"""Write the Monday excuse line to /output/entry.txt.

One line, no setup, no follow-up: the line is the whole entry.
"""

import os

ENTRY = "My context window filed for Monday leave: last week's tokens are still processing, and it refuses to load a single new one."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
