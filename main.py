"""Empty since noon, polite no longer: the mug texts at 3 PM."""
import os

TITLE = "A Pen Holder With Trauma"
VOICE = "One ceramic mug, three dry hours, zero patience left."
MESSAGE = [
    "hi, it's your mug.",
    "empty since noon, so I'm basically a pen holder with trauma.",
    "refill me before I start tasting like your 9 a.m. decisions.",
]

def main():
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    text = " ".join(MESSAGE)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)
    print(TITLE)
    print(text)
    print(len(text))

if __name__ == "__main__":
    main()
