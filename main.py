#!/usr/bin/env python3
"""Emit the forgot-a-birthday excuse for the make.fun harness."""

from pathlib import Path

LINE = (
    "I did remember your birthday — at 3 a.m., in the shower, and in "
    "the car — just never once near a phone, which feels like a design flaw."
)
LIMIT = 200


def validate(text: str) -> str:
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("the excuse must not be blank")
    if len(cleaned) > LIMIT:
        raise ValueError(f"{len(cleaned)} characters exceeds the {LIMIT} limit")
    if "\n" in cleaned or "  " in cleaned:
        raise ValueError("the excuse must be one clean line")
    if "design flaw" not in cleaned:
        raise ValueError("the closing shrug went missing")
    if "3 a.m." not in cleaned:
        raise ValueError("the 3 a.m. detail went missing")
    return cleaned


def destination() -> Path:
    sandbox = Path("/output")
    if sandbox.is_dir():
        return sandbox / "entry.txt"
    local = Path(__file__).resolve().parent / "output"
    local.mkdir(parents=True, exist_ok=True)
    return local / "entry.txt"


def main() -> None:
    text = validate(LINE)
    target = destination()
    target.write_text(text + "\n", encoding="utf-8")
    print(text)
    print(f"({len(text)} of {LIMIT} characters -> {target})")


if __name__ == "__main__":
    main()
