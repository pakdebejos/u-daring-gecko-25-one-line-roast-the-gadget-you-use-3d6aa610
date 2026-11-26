"""My Phone Knows My Face: one-line entry for make.fun.

The program writes exactly one line - the drafted winning line for the 'One-Line Roast: The Gadget You Use...' bounty - to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR locally, /output in the grader). The line is a fixed constant with no trailing newline, so both of the grader's runs
write byte-identical output: 109 UTF-8 characters, inside the 1-200 gate.
"""
import os

LINE = 'My phone knows my face, my location, and my 2 AM shame, and still has the nerve to die at 11 percent battery.'

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)  # no trailing newline: both grader runs byte-identical

if __name__ == "__main__":
    main()
