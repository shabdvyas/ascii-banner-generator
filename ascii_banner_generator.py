"""ASCII Banner Generator - turn any text into big ASCII-art banners."""
import argparse, sys

FONT = {'A': [' ### ', '#   #', '#####', '#   #', '#   #'], 'B': ['#### ', '#   #', '#### ', '#   #', '#### '], 'C': [' ####', '#    ', '#    ', '#    ', ' ####'], 'D': ['#### ', '#   #', '#   #', '#   #', '#### '], 'E': ['#####', '#    ', '#### ', '#    ', '#####'], 'F': ['#####', '#    ', '#### ', '#    ', '#    '], 'G': [' ####', '#    ', '#  ##', '#   #', ' ### '], 'H': ['#   #', '#   #', '#####', '#   #', '#   #'], 'I': ['#####', '  #  ', '  #  ', '  #  ', '#####'], 'J': ['  ###', '   # ', '   # ', '#  # ', ' ##  '], 'K': ['#   #', '#  # ', '###  ', '#  # ', '#   #'], 'L': ['#    ', '#    ', '#    ', '#    ', '#####'], 'M': ['#   #', '## ##', '# # #', '#   #', '#   #'], 'N': ['#   #', '##  #', '# # #', '#  ##', '#   #'], 'O': [' ### ', '#   #', '#   #', '#   #', ' ### '], 'P': ['#### ', '#   #', '#### ', '#    ', '#    '], 'Q': [' ### ', '#   #', '#   #', '#  # ', ' ## #'], 'R': ['#### ', '#   #', '#### ', '#  # ', '#   #'], 'S': [' ####', '#    ', ' ### ', '    #', '#### '], 'T': ['#####', '  #  ', '  #  ', '  #  ', '  #  '], 'U': ['#   #', '#   #', '#   #', '#   #', ' ### '], 'V': ['#   #', '#   #', '#   #', '#   #', ' # # '], 'W': ['#   #', '#   #', '# # #', '## ##', '#   #'], 'X': ['#   #', ' # # ', '  #  ', ' # # ', '#   #'], 'Y': ['#   #', ' # # ', '  #  ', '  #  ', '  #  '], 'Z': ['#####', '   # ', '  #  ', ' #   ', '#####'], '0': [' ### ', '#  ##', '# # #', '##  #', ' ### '], '1': ['  #  ', ' ##  ', '  #  ', '  #  ', '#####'], '2': [' ### ', '#   #', '  ## ', ' #   ', '#####'], '3': ['#### ', '    #', ' ### ', '    #', '#### '], '4': ['#   #', '#   #', '#####', '    #', '    #'], '5': ['#####', '#    ', '#### ', '    #', '#### '], '6': [' ### ', '#    ', '#### ', '#   #', ' ### '], '7': ['#####', '    #', '   # ', '  #  ', '  #  '], '8': [' ### ', '#   #', ' ### ', '#   #', ' ### '], '9': [' ### ', '#   #', ' ####', '    #', ' ### '], ' ': ['     ', '     ', '     ', '     ', '     '], '!': ['  #  ', '  #  ', '  #  ', '     ', '  #  '], '?': [' ### ', '#   #', '  ## ', '     ', '  #  '], '.': ['     ', '     ', '     ', '     ', '  #  '], '-': ['     ', '     ', '#####', '     ', '     ']}

def render(text, char="#", style="block"):
    text = text.upper()
    rows = [""] * 5
    for ch in text:
        glyph = FONT.get(ch, FONT[" "])
        for i in range(5):
            rows[i] += glyph[i].replace("#", char) + " "
    if style == "shadow":
        shadowed = []
        for i, row in enumerate(rows):
            shadowed.append(row)
        rows = rows + [" " * 2 + r.replace(char, ".") for r in rows]
    elif style == "frame":
        width = max(len(r) for r in rows)
        border = "+" + "-" * (width + 2) + "+"
        rows = [border] + ["| " + r.ljust(width) + " |" for r in rows] + [border]
    return "\n".join(rows)

def main():
    p = argparse.ArgumentParser(description="Generate big ASCII-art text banners.")
    p.add_argument("text", nargs="?", default="HELLO", help="Text to turn into a banner")
    p.add_argument("--char", default="#", help="Character used to draw the banner")
    p.add_argument("--style", choices=["block", "shadow", "frame"], default="block",
                   help="Banner style")
    args = p.parse_args()
    print(render(args.text, char=args.char, style=args.style))

if __name__ == "__main__":
    main()
