"""One-line joke about robots taking over everyday life.

Writes a single line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt
for local testing). The output is deterministic: the same joke every run.
"""

import os

JOKE = (
    "Our robot vacuum quit cleaning under the sofa and now just sends me "
    "photos of what it found down there, captioned 'explain this'."
)


def main() -> None:
    # The gate: /output/entry.txt must be UTF-8 text of 1 to 240 characters,
    # not only white space. Fail loudly here rather than ship an invalid entry.
    joke = JOKE.strip()
    assert 1 <= len(joke) <= 240, f"joke is {len(joke)} chars, must be 1-240"
    assert "\n" not in joke, "joke must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")
    os.chmod(path, 0o644)
    print(JOKE)


if __name__ == "__main__":
    main()
