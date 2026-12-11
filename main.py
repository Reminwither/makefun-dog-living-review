"""Write the dog's one-line Yelp review of living with its owner."""

import os

ENTRY_TEXT = (
    "3 stars. He apologises to Kevin the vacuum, never to me for baths, "
    "and still thinks I believe 'park' means the vet. But his hand finds "
    "my ear in the dark, so I renew the lease."
)


def main() -> None:
    """Write ENTRY_TEXT as UTF-8 with no trailing newline."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
