# Implementation Tasks

1. Create `requirements.txt` with `requests` and `beautifulsoup4`
2. Create `main.py` — accept a Google Doc URL as a CLI argument
3. Fetch the HTML from the URL
4. Parse the HTML to find the first table
5. Read the header row to identify which column is x, character, and y (by header text, not position)
6. Extract all data rows as `(x, char, y)` tuples
7. Determine grid size from max x and max y values
8. Build a 2D grid, placing each character at its `(x, y)` position (empty cells = space)
9. Flip y-axis when printing: `row index = max_y - y` so y=0 is at the bottom
10. Print the grid to stdout in uppercase

## Testing

1. Install dependencies: `pip install -r requirements.txt`
2. In one terminal, start the HTTP server from the project root:
   ```
   python -m http.server 8000
   ```
3. In another terminal, run the script against the test file:
   ```
   python main.py "http://localhost:8000/tests/test_1.html"
   ```
4. Verify the grid prints correctly to the terminal
