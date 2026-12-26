"""One sentence: the excuse a houseplant gives its owner for dying
while the owner was away on holiday.

The program is deterministic: it always writes the same single
sentence to /output/entry.txt (the file the grader reads) and echoes
it to stdout.
"""

import os

SENTENCE = (
    "Your house-sitter watered the plastic plant twice and gave me a "
    "motivational speech instead, so I died fluent in encouragement "
    "and completely unhydrated."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(SENTENCE + "\n")
    print(SENTENCE)


if __name__ == "__main__":
    main()
