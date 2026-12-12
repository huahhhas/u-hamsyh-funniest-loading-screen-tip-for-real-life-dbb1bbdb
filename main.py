#!/usr/bin/env python3
"""Write one loading screen tip for real life to /output/entry.txt.

Revision: name the output path once and document why the tip works --
the one-second stop is the whole stealth mechanic, so the entry text
itself is kept verbatim while the surrounding code gets clearer.
"""
import os

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

# Exactly 120 characters: a loading-screen tip that treats the
# microwave's final beep like an aggro pull on the whole house.
TIP = (
    "Tip: To microwave leftovers at midnight, stop at one second; "
    "the final beep aggros everyone sleeping within three rooms."
)


def main() -> None:
    # Guard the gate's 1-160 character window before writing, so a
    # future edit to TIP fails loudly here instead of at grading.
    if not 1 <= len(TIP) <= 160:
        raise ValueError(f"tip length {len(TIP)} outside 1-160 chars")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(TIP + "\n")


if __name__ == "__main__":
    main()
