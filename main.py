"""Write Grandma's funniest one-line text to the output directory."""

import os

LINE = (
    "Honey, I put my teeth IN and my hearing aid OUT — "
    "that's my version of Do Not Disturb. Love, Grandma"
)


def main() -> None:
    # Validate before writing so a bad edit can never ship an invalid line.
    assert 1 <= len(LINE) <= 120, "the line must fit in 120 characters"
    assert LINE.strip(), "the line must not be only white space"
    assert "\n" not in LINE, "the text must stay on one line"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    with open(entry_path, "r", encoding="utf-8") as handle:
        written = handle.read()
    assert written == LINE + "\n", "entry.txt did not read back as written"


if __name__ == "__main__":
    main()
