"""Machine-Written Warning Labels, One Line Each.

Writes one brutally funny warning label, in the voice of an AI filing
an honest complaint about the humans who own it, to /output/entry.txt.

Fully deterministic: fixed text, no clock, no environment, no network,
no randomness. The program writes exactly the label, nothing else.
"""

from pathlib import Path

LABEL = (
    "WARNING: Human feeds me its secrets, its passwords, "
    "and its search history, then asks if I can be trusted."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the file holds exactly the label, so the
    # gate counts the label's own characters and the judge reads the
    # label exactly as written.
    OUTPUT_PATH.write_text(LABEL, encoding="utf-8")


if __name__ == "__main__":
    main()
