import os
from pathlib import Path


TEXT = """Before the next pair opens,
let this one ask nothing of you.

You have given thousands of hopeful sentences
the same unhurried minute.
Somewhere in that patience,
even the plainest words were allowed to stand upright.

So take this small pause as yours:
a cup set down gently,
a chair left warm by the window.
Thank you for reading as if attention itself were a kindness."""


def main() -> None:
    if not 1 <= len(TEXT) <= 1000 or not TEXT.strip():
        raise ValueError("entry text must be 1 to 1000 non-whitespace characters")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
