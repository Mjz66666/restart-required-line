"""Write the one-line make.fun bounty entry."""

import os

SENTENCE = (
    "Restart required to finish updating. Yes, right now, mid-sentence, "
    "with your cursor blinking in the one tab you cannot reconstruct from memory."
)


def validate(sentence: str) -> None:
    if not 1 <= len(sentence) <= 199:
        raise ValueError("Entry must contain 1–199 characters.")


def write_entry(sentence: str, output_dir: str) -> None:
    validate(sentence)
    output_dir = os.path.abspath(output_dir)
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as entry:
        entry.write(sentence + "\n")
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    write_entry(SENTENCE, os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
