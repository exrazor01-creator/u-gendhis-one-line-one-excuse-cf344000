"""Write one funny sentence excusing another delay at a game studio.

The excuse is the lead designer silently uninstalling the final
build and asking for two more years just to fix the menu. It works
in a single breath: no setup, no list, no explanation of the delay
beyond the one image, and it is believable precisely because every
gamer has watched a studio do exactly this kind of thing, just
never said out loud. The laugh is the quiet uninstall - the verdict
no meeting could ever deliver - and the menu is the smallest
possible thing to demand two more years for.

Gate guard: the entry must be UTF-8 text of 1 to 200 characters, a
single line, and not only white space - the same gate the sealed
scorer applies to /output/entry.txt. Refuse to write anything that
fails it, so a bad line can never reach the judge.
"""

from pathlib import Path

ENTRY = (
    "Our lead designer played the final build, uninstalled it in "
    "silence, and asked for two more years to fix the menu."
)

MIN_CHARS = 1
MAX_CHARS = 200


def validate(text: str) -> None:
    """Raise SystemExit unless the text passes the scorer's gate."""
    if not isinstance(text, str):
        raise SystemExit("entry is not text")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise SystemExit(
            f"entry is {len(text)} characters, must be {MIN_CHARS}-{MAX_CHARS}"
        )
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if not text.strip():
        raise SystemExit("entry must not be only white space")
    if text != text.strip():
        raise SystemExit("entry must not have leading or trailing white space")
    if any(ord(ch) < 32 for ch in text):
        raise SystemExit("entry must not contain control characters")
    text.encode("utf-8")  # raises if the text is not valid UTF-8


def main() -> None:
    validate(ENTRY)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
