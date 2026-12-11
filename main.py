import os

# A one-line excuse for being late, at most 200 characters.
# The cat is a snooze button with legal authority; diplomacy failed.
# Revised: the treaty now costs tuna, which every cat owner believes.
LINE = (
    "My alarm went off, my cat sat on it like a snooze button with "
    "legal authority, and the peace treaty we negotiated cost me "
    "twenty minutes and a tin of tuna."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
