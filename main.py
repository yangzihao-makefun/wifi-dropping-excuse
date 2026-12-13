import os

# The router did not break; it read the agenda and chose peace.
# Only the fridge still gets a connection.
# Revised: emotional leave is the excuse; fridge is the punchline.
LINE = 'Sorry I dropped — my Wi-Fi saw the meeting agenda, filed for emotional leave, and now only connects to the fridge.'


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
