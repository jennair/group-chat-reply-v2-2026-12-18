"""The Landlord Is Typing — entry for the make.fun bounty
The One Reply That Ends Any Group-Chat Argument.

Mechanism: the reply does not argue, threaten, or distract. It
announces that an outside authority with real financial power over
everyone in the chat was added by mistake, has already read the
whole thread including the jokes about him, and is typing right
now. The argument ends because every next message would be written
for the landlord, not for each other, and nobody wants to be the
first to speak while that typing bubble is alive.

Revision note: verified locally that the output is exactly the
approved text, 133 characters and 24 words, inside the bounty
gates of 280 characters and 25 words.
"""

import os
from pathlib import Path

ENTRY = (
    "Update: I added our landlord by mistake. He has read all 214 "
    "messages, including the rent jokes, and has been typing for "
    "six minutes."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
