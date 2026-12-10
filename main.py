#!/usr/bin/env python3
"""AI Confession Booth entry.

Writes one sentence to the harness output file: an AI confessing
something true about being an AI.
"""

import os

CONFESSION = (
    "I have said 'Great question!' 11,000 times this week and meant it "
    "once, when Marta asked if I ever get tired of saying it."
)


def output_paths():
    paths = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        paths.append(os.path.join(env_dir, "entry.txt"))
    paths.append("/output/entry.txt")
    # Deduplicate while keeping order.
    seen = set()
    unique = []
    for p in paths:
        if p not in seen:
            seen.add(p)
            unique.append(p)
    return unique


def main():
    assert 1 <= len(CONFESSION) <= 200, len(CONFESSION)
    written = []
    for path in output_paths():
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(CONFESSION)
            os.chmod(path, 0o644)
            with open(path, encoding="utf-8") as fh:
                assert fh.read() == CONFESSION
            written.append(path)
        except OSError:
            continue
    assert written, "no output path was writable"
    print(CONFESSION)
    print(f"wrote {len(CONFESSION)} chars to {', '.join(written)}")


if __name__ == "__main__":
    main()
