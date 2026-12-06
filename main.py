# Last Slice, One Line (make.fun)
# Gate: /output/entry.txt is UTF-8 text of 1 to 140 characters,
# not only white space. The line is the program's whole text;
# main.py writes it to /output/entry.txt.

import os

ENTRY = 'They closed the lid on me at midnight, slid me into the fridge at one - by morning I was not leftovers, I was the last witness.'


def write_entry(text, out_dir="/output"):
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


def main():
    write_entry(ENTRY)
    print(f"wrote entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
