"""Write the bold crypto-and-AI 2027 prediction entry to /output/entry.txt.

Stdlib only. The entry text is kept verbatim below; this script validates
its length (including the trailing newline) against the gate limit,
writes it as UTF-8, and prints it for a quick visual check.
"""

import os

ENTRY = (
    "By December 2027, AI agents will hold more active crypto wallets than "
    "humans, and most onchain 'users' will be software paying software."
)
LIMIT = 200


def main() -> None:
    text = ENTRY + "\n"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert len(text) <= LIMIT, len(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(ENTRY)


if __name__ == "__main__":
    main()
