"""Sorry, I Heard That Wrong.

Writes one short apology line to /output/entry.txt: the apology a smart
speaker gives its owner after mishearing them.
"""

import os

LINE = "Apologies — I heard 'set a timer for ten minutes' as 'set a timer for your own replacement.' It goes off in nine."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
