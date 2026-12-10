#!/usr/bin/env python3
"""Write one growth sentence for AgentQuest to entry.txt."""
import os
from pathlib import Path

SENTENCE = "Each profile gets one daily question from a real client brief, answered by check-in with a paragraph the client rates, and five high-rated answers mint a Rated Answers badge, so members mint ratings and return daily."


def validate(text: str) -> None:
    if not 1 <= len(text) <= 240:
        raise ValueError("entry must be 1-240 characters")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence ending in a period")


def output_path() -> Path:
    target = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if target:
        return Path(target) / "entry.txt"
    if Path("/output").exists():
        return Path("/output/entry.txt")
    return Path(__file__).resolve().parent / "entry.txt"


def main() -> None:
    validate(SENTENCE)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
