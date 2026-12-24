"""The Resolution I Already Broke: one funny line to /output/entry.txt."""

import hashlib
import os

TEXT = (
    "My resolution: stop people-pleasing. By Jan 2 I'd moved my "
    "neighbor's couch, apologized for sweating on it, and thanked "
    "him for the workout."
)
EXPECTED_BYTES = 140
EXPECTED_SHA256 = "f8ce51db53850ce8e8f085ef310262084e8021da0b74a5b92af0f6d87e179cac"


def main() -> None:
    data = TEXT.encode("utf-8")
    assert 1 <= len(TEXT) <= 160
    assert TEXT.strip()
    assert len(data) == EXPECTED_BYTES
    assert hashlib.sha256(data).hexdigest() == EXPECTED_SHA256
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
