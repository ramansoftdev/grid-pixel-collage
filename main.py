import sys
import requests
from bs4 import BeautifulSoup


def fetch_html(url):
    response = requests.get(url)
    response.raise_for_status()
    response.encoding = "utf-8"
    return response.text


REQUIRED_COLUMNS = {"x-coordinate", "character", "y-coordinate"}


def find_table(html):
    soup = BeautifulSoup(html, "html.parser")
    for table in soup.find_all("table"):
        first_row = table.find("tr")
        if first_row:
            headers = {cell.get_text(strip=True).lower() for cell in first_row.find_all("td")}
            if REQUIRED_COLUMNS.issubset(headers):
                return table
    raise ValueError(f"No table found with columns: {REQUIRED_COLUMNS}")


def extract_rows(table, col):
    data = []
    for row in table.find_all("tr")[1:]:
        cells = row.find_all("td")
        x = int(cells[col["x"]].get_text(strip=True))
        char = cells[col["char"]].get_text(strip=True)
        y = int(cells[col["y"]].get_text(strip=True))
        if len(char) != 1:
            raise ValueError(f"Expected single character, got: {repr(char)}")
        data.append((x, char, y))
    return data


def build_grid(data, max_x, max_y):
    grid = [[" "] * (max_x + 1) for _ in range(max_y + 1)]
    for x, char, y in data:
        grid[max_y - y][x] = char
    return grid


def compute_grid_size(data):
    max_x = max(x for x, _, _ in data)
    max_y = max(y for _, _, y in data)
    return max_x, max_y


def parse_column_indices(header_row):
    headers = [cell.get_text(strip=True).lower() for cell in header_row.find_all("td")]
    required = {"x-coordinate", "character", "y-coordinate"}
    missing = required - set(headers)
    if missing:
        raise ValueError(f"Missing columns: {missing}")
    return {
        "x": headers.index("x-coordinate"),
        "char": headers.index("character"),
        "y": headers.index("y-coordinate"),
    }


def main():
    if len(sys.argv) != 2:
        print("Usage: python main.py google document url mising!")
        sys.exit(1)

    url = sys.argv[1]
    try:
        html = fetch_html(url)
        table = find_table(html)
        rows = table.find_all("tr")
        col = parse_column_indices(rows[0])
        data = extract_rows(table, col)
    except requests.exceptions.RequestException as e:
        print(f"Error fetching URL: {e}")
        sys.exit(1)
    except ValueError as e:
        print(f"Error: {e}")
        sys.exit(1)
    max_x, max_y = compute_grid_size(data)
    grid = build_grid(data, max_x, max_y)
    for row in grid:
        print("".join(row).upper())


if __name__ == "__main__":
    main()
