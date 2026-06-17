import sys
import random
from pyfiglet import Figlet


def main():
    figlet = Figlet()
    fonts = figlet.getFonts()

    # Handle command-line arguments
    if len(sys.argv) == 1:
        # No arguments → random font
        font = random.choice(fonts)

    elif len(sys.argv) == 3:
        # Must be -f or --font followed by a valid font name
        if sys.argv[1] not in ["-f", "--font"]:
            sys.exit("Invalid usage")

        if sys.argv[2] not in fonts:
            sys.exit("Invalid usage")

        font = sys.argv[2]

    else:
        sys.exit("Invalid usage")

    figlet.setFont(font=font)

    text = input("Input: ")
    print(figlet.renderText(text))


if __name__ == "__main__":
    main()