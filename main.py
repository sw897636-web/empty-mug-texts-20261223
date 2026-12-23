# SPDX-License-Identifier: MIT
"""Write the 3 PM empty-mug text message to the output directory."""

import os
from pathlib import Path

ENTRY = (
"3pm. Nice mouse wiggle. Slack believes you. I'm empty. "
"Refill me and your secret stays with me, accomplice."
)

assert 1 <= len(ENTRY) <= 160, "entry must fit the 160-character cap"

OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
(OUTPUT_DIR / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
