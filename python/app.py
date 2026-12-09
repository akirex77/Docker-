#!/usr/bin/env python3
"""Display a chunky, terminal-colored panda inspired by the supplied image."""

# One character below represents one pixel. Two terminal columns are used for
# each pixel so that the picture looks close to square in a typical terminal.
ART = [
    "      KKKKKKKKKKKKKKKK      ",
    "      KKKKKKKKKKKKKKKK      ",
    "      KKKGGGGGGGGGGKKKK      ",
    "      KKKWWWWWWWWWWKKKK      ",
    "    KKKWWWWWWWWWWWWWWKKKK    ",
    "    KKKWWWWWWWWWWWWWWKKKK    ",
    "  KKKWWWWWWWWWWWWWWWWWWKKKK  ",
    "  KKKWWWWWWWWWWWWWWWWWWKKKK  ",
    "KKKKWWWWWWWWWWWWWWWWWWWWKKKK",
    "KKKKWWWWWWWWWWWWWWWWWWWWKKKK",
    "KKKKWWWWKKKKWWWWKKKKWWWWKKKK",
    "KKKKWWWWKKKKWWWWKKKKWWWWKKKK",
    "KKKKWWWWKKKKWWWWKKKKWWWWKKKK",
    "KKKKWWWWWWWWKKKKWWWWWWWWKKKK",
    "KKKKWWWWWWWWKKKKWWWWWWWWKKKK",
    "KKKKWWWWWWWWWWWWWWWWWWWWKKKK",
    "KKKKWWWWWWWWWWWWWWWWWWWWKKKK",
    "  KKKWWWWWWWWWWWWWWWWWWKKKK  ",
    "  GKKWWWWWWWWWWWWWWWWWWKKKG  ",
    "  GGKKWWWWWWWWWWWWWWWWKKKGG  ",
    "    GGKKWWWWWWWWWWWWKKKGG    ",
    "      GKKKKKKKKKKKKKKGG      ",
]

COLORS = {
    "K": "\033[40m",  # black
    "W": "\033[47m",  # white
    "G": "\033[100m", # gray
    " ": "\033[40m",  # black background
}
RESET = "\033[0m"


def main():
    for row in ART:
        print("".join(COLORS[pixel] + "  " for pixel in row) + RESET)


if __name__ == "__main__":
    main()