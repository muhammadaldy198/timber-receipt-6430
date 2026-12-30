# SPDX-License-Identifier: MIT
"""Write the stamped strangers build log to /output/entry.txt."""
import os

TEXT = ""


def main():
    assert 1 <= len(TEXT) <= 1000, len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
