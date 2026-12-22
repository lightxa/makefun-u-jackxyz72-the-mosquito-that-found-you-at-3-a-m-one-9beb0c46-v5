from pathlib import Path

LINE = "3:03 a.m., I sat on your snooze button and bit your pinky toe. You're welcome, morning person."

def main():
    out = Path("output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()
