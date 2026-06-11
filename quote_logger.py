import datetime
import os
import sys

QUOTES_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "quotes.md")
VALID_CATEGORIES = ["inspiration", "funny", "learning"]


def get_input():
    quote = input("Enter a quote: ").strip()
    if not quote:
        print("Quote cannot be empty.")
        return None, None

    category = input("Category (inspiration/funny/learning): ").strip().lower()
    if category not in VALID_CATEGORIES:
        print(f"Invalid category. Choose from: {', '.join(VALID_CATEGORIES)}")
        return None, None

    return quote, category


def save_quote(quote, category):
    heading = f"## {category.capitalize()}"
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    entry = f'- "{quote}" — {timestamp}\n'

    if os.path.exists(QUOTES_FILE):
        with open(QUOTES_FILE, "r", encoding="utf-8") as f:
            lines = f.readlines()
    else:
        lines = []

    section_index = None
    for i, line in enumerate(lines):
        if line.strip() == heading:
            section_index = i
            break

    if section_index is not None:
        insert_at = section_index + 1
        for i in range(section_index + 1, len(lines)):
            if lines[i].startswith("##"):
                break
            insert_at = i + 1
        lines.insert(insert_at, entry)
    else:
        if lines and lines[-1].strip():
            lines.append("\n")
        lines.append(heading + "\n")
        lines.append(entry)

    with open(QUOTES_FILE, "w", encoding="utf-8") as f:
        f.writelines(lines)

    print(f'Saved under "{heading}" in {QUOTES_FILE}')


def main():
    if len(sys.argv) == 3:
        quote = sys.argv[1].strip()
        category = sys.argv[2].strip().lower()
        if not quote:
            print("Quote cannot be empty.")
            return
        if category not in VALID_CATEGORIES:
            print(f"Invalid category. Choose from: {', '.join(VALID_CATEGORIES)}")
            return
    else:
        quote, category = get_input()

    if quote and category:
        save_quote(quote, category)


if __name__ == "__main__":
    main()
