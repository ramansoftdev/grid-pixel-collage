# Grid Pixel Collage

Fetches a public Google Doc containing a table of Unicode characters and their (x, y) coordinates, assembles them into a 2D grid, and prints the result to the terminal as a pixel graphic.

## How it works

The Google Doc must contain a table with three columns: `x-coordinate`, `Character`, and `y-coordinate`. The script places each character at its position on a grid (x increases right, y increases up, origin at bottom-left) and prints the assembled graphic in uppercase.

## Setup

1. Create and activate a virtual environment:
   ```
   python -m venv .venv
   .venv\Scripts\activate
   ```

2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

## Usage

```
python main.py "<google-doc-url>"
```

Example:
```
python main.py "https://docs.google.com/document/d/e/YOUR_DOC_ID/pub"
```

## Testing locally

1. Start a local HTTP server from the project root:
   ```
   python -m http.server 8000
   ```

2. In a second terminal, run against the test file:
   ```
   python main.py "http://localhost:8000/tests/test_1.html"
   ```
