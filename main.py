import os
import re

ENTRY = (
    "Before you touch a line of code, run the failing test fifty times "
    "in a row, because a single pass proves the bug is flaky state, not "
    "broken logic, and saves you a rewrite of working code."
)


def validate(text):
    encoded = text.encode("utf-8")
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1-200 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if len(re.findall(r"[.!?](\s|$)", text)) != 1:
        raise ValueError("entry must be exactly one sentence")
    return encoded


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(validate(ENTRY))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
