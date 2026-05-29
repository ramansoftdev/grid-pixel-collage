# Requirements: Grid Pixel Collage

## Overview

A Python script that fetches a table from a public Google Doc, places Unicode characters on a 2D grid according to their coordinates, and prints the resulting grid to the terminal so the user can visually read the hidden message.

## Input

- A Google Doc URL provided as a command-line argument.
- The doc contains a table with exactly 3 columns:
  - `x-coordinate` — integer >= 0, increases to the right
  - `Character` — a single Unicode character (e.g. `█`, space, symbols)
  - `y-coordinate` — integer >= 0, increases upward (0,0 is bottom-left origin)

## Processing

1. Fetch the Google Doc as an HTML export.
2. Parse the table and extract all (x, character, y) rows.
3. Determine grid dimensions from the max x and max y values.
4. Place each character at its (x, y) position on the grid.
5. Any grid cell with no character assigned should be rendered as a space.

## Output

- Print the grid to stdout, row by row.
- y=max is the top row; y=0 is the bottom row (y increases upward).
- x=0 is the leftmost column; x=max is the rightmost.
- The hidden message consists of one or more uppercase letters.
- All output is printed in uppercase.
- The script prints the assembled character grid as a graphic to the terminal — the visual shape of the characters forms the message.
- No OCR — the user reads the printed grid visually.

## Constraints

- Python 3.x
- Dependencies: `requests`, `beautifulsoup4`
- No API key or authentication required — the Google Doc must be publicly accessible.
- Column order in the table may vary; detect columns by header name.
