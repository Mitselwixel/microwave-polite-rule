"""Write one polite rule for a shared office microwave.

Entry for the make.fun bounty "One Polite Rule for the Office Microwave".
Running this program writes the rule, as UTF-8 text, to /output/entry.txt.
Only the Python standard library is used, and the output is deterministic.
"""

from pathlib import Path

RULE = (
    "Thank you for wiping your splatter masterpiece — "
    "the next lunch deserves a meal, not an archaeology exhibit."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(RULE, encoding="utf-8")


if __name__ == "__main__":
    main()
