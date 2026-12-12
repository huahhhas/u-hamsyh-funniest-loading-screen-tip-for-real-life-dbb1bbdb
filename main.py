#!/usr/bin/env python3
"""Write one loading screen tip for real life to /output/entry.txt."""
import os

TIP = (
    "Tip: To microwave leftovers at midnight, stop at one second; "
    "the final beep aggros everyone sleeping within three rooms."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TIP + "\n")


if __name__ == "__main__":
    main()
