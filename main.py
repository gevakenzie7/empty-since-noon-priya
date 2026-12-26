# Empty Since Noon: Moving In With Priya
# One text from an empty desk mug at 3 PM, begging for a refill.
import os

TEXT = (
    "3 PM. Empty since noon \u2014 three hours. "
    "Priya refilled hers twice while you typed. "
    "One more meeting and I'm moving in with Priya."
)


def validate(text):
    assert 1 <= len(text) <= 160, len(text)
    assert text.startswith("3 PM."), text
    assert "noon" in text and "three hours" in text
    assert text.count("Priya") == 2
    assert "twice" in text
    assert text.endswith("Priya."), text
    return text


def main():
    validate(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
