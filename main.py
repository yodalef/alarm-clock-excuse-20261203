# Entry for "The Alarm Clock's Funniest Excuse" — a make.fun one-liner.
import os

TEXT = "I rang at six. You hit snooze nine times and called it a negotiation. I just signed the treaty."
LIMIT = 100


def entry() -> str:
    text = TEXT.strip()
    assert text, "the excuse must not be empty"
    assert len(text) <= LIMIT, "the excuse is over the 100 character limit"
    return text


def main() -> None:
    text = entry()
    targets = {"/output/entry.txt"}
    base = os.environ.get("OUTPUT_DIR")
    if base:
        targets.add(os.path.join(base, "entry.txt"))
        targets.add(os.path.join(base, "output", "entry.txt"))
    for path in sorted(targets):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)


if __name__ == "__main__":
    main()
