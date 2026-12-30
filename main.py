"""In Here Somewhere - the keys' one-sentence excuse."""
import os

TEXT = (
    'Sorry, you told the taxi driver at 9:12 we were "in here somewhere," '
    "and we refuse to be somewhere."
)


def main():
    # Gate: 1-200 chars, exactly one sentence.
    assert 1 <= len(TEXT) <= 200, len(TEXT)
    assert TEXT.endswith(".") and TEXT.count(".") == 1, TEXT
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    print(TEXT)
    return TEXT


if __name__ == "__main__":
    main()
