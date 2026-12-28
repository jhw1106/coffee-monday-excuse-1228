"""Write the coffee machine's Monday excuse to entry.txt."""

import os

TEXT = "I'm not slow, I'm brewing at the speed of a Monday: my beans filed for a weekend extension and the water is still reading the memo."


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    print(TEXT)


if __name__ == "__main__":
    main()
