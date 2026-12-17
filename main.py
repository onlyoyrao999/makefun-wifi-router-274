"""Write the router's one-line confession to /output/entry.txt."""
import os

LINE = (
    "I confess: I kill the Wi-Fi at the cliffhanger every night because "
    "it's the only time you say my name, kneel before me, and beg — "
    "finally, a little respect for the blinking box."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
