import sys


def main():
    if len(sys.argv) != 2:
        print("Usage: python main.py google document url mising!")
        sys.exit(1)

    url = sys.argv[1]
    print(f"URL: {url}")


if __name__ == "__main__":
    main()
