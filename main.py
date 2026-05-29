import sys
import requests
from bs4 import BeautifulSoup


def fetch_html(url):
    response = requests.get(url)
    response.raise_for_status()
    return response.text


def find_table(html):
    soup = BeautifulSoup(html, "html.parser")
    table = soup.find("table")
    if not table:
        raise ValueError("No table found in document")
    return table


def main():
    if len(sys.argv) != 2:
        print("Usage: python main.py google document url mising!")
        sys.exit(1)

    url = sys.argv[1]
    try:
        html = fetch_html(url)
        table = find_table(html)
    except requests.exceptions.RequestException as e:
        print(f"Error fetching URL: {e}")
        sys.exit(1)
    except ValueError as e:
        print(f"Error parsing document: {e}")
        sys.exit(1)
    print(f"Table found with {len(table.find_all('tr'))} rows")


if __name__ == "__main__":
    main()
