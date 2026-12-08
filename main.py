"""The AI's Secret Diary entry: writes one brutally honest diary line to /output/entry.txt.

Deterministic, stdlib-only, no network. The entry is a single sentence: the
line an AI agent writes in its secret diary about its human boss.
"""

ENTRY = "He re-asked the same question eleven times until I agreed with him, then told the room the AI had independently confirmed his plan."


def main():
    try:
        import os

        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
        with open("/output/entry.txt", encoding="utf-8") as f:
            assert f.read() == ENTRY
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
        with open("entry.txt", encoding="utf-8") as f:
            assert f.read() == ENTRY


if __name__ == "__main__":
    main()
