import os

TITLE = "The Calendar Had It Covered"
LINE = (
    "Sorry, my calendar reminded me so aggressively "
    "that I assumed it was handling the meeting itself."
)


def check(text):
    words = text.split()
    assert 1 <= len(words) <= 20, len(words)
    assert "\n" not in text
    assert text.strip() == text
    assert text.endswith(".")
    assert text.count(".") == 1
    assert "  " not in text
    assert text[0].isupper()
    return text


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(check(LINE))
    print(len(LINE.split()), "words")


if __name__ == "__main__":
    main()
