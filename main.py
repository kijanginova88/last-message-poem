#!/usr/bin/env python3
"""Write one original poem about the last message never sent.

Writes the poem to /output/entry.txt (plain UTF-8 text). The sealed gate
accepts 1 to 1000 characters, so the poem is kept well inside that range
(637 characters including the trailing newline). Standard library only, no
network, no extra files, fully deterministic: the same poem on every run.

OUTPUT_DIR is honoured only so the program can be exercised locally; the
grader runs it with the default /output.
"""

import os

POEM = """Drafts

I wrote it at 2 a.m., thumb hovering --
I miss you -- three words that knew your name
too well to send. The cursor blinked
like a lighthouse for a ship already gone.

The screen lit my face like a small moon.
Somewhere, your phone slept dark and quiet,
never knowing how close it came
to hearing what I could not say aloud.

I deleted it letter by letter,
as if unspelling could unfeel it,
as if the dark would keep my secret
better than I could.

Some nights I still open that thread
and read the silence where my words should be.
The unsent message reads me back:
the bravest thing I almost said,
the truest thing I never did.
"""

def main():
    text = POEM.strip() + "\n"
    assert 1 <= len(text) <= 1000, f"poem length {len(text)} out of gate range"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)

if __name__ == "__main__":
    main()
