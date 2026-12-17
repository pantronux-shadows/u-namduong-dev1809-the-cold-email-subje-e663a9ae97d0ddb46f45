"""Write the cold-email subject-line entry to /output/entry.txt."""

import os

ENTRY = (
    "Formula: Idea for [Company]'s [area]: [specific offer]\n"
    "Example: Idea for Harbor Supply's checkout page: 3 fixes for 68% drop-off\n"
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
