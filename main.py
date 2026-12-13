import os

# Wi-Fi excuse entry: the router is not broken, it is unionising.
# It read the agenda, chose peace, and filed the paperwork.
# Only the fridge, blameless and cold, keeps its connection.
# Revision: the excuse stays one line, exactly as asked.
LINE = (
    "Sorry I dropped \u2014 my Wi-Fi saw the meeting agenda, filed for "
    "emotional leave, and now only connects to the fridge."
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
