import os

LINE = "★★★★☆ Human weighs sourdough flour to the gram, muttering about hydration; I sit exactly 4 inches from the oven, and the loaf emerges with one perfect paw print."

DEFAULT_OUTPUT_DIR = "/output"
ENTRY_FILENAME = "entry.txt"


def write_entry():
    """Write the one-line review to entry.txt and return its path."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR)
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, ENTRY_FILENAME)
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    return entry_path


def main():
    write_entry()
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
