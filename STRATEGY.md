# Strategy — "Drafts"

## The idea
One poem about the one message everybody has: the text typed at 2 a.m. and
deleted. The poem never names the recipient and never explains the feeling —
it stages the moment itself (thumb hovering, blinking cursor, glowing screen)
so the reader feels the message instead of being told about it.

## Form and craft
- Free verse in four short stanzas, plain English, 637 characters (inside the
  sealed gate's 1–1000 range). No title page, no dedication, no extra text:
  the program writes only the poem.
- Imagery carries the feeling: the cursor as "a lighthouse for a ship already
  gone", the screen as "a small moon", the phone "dark and quiet". Deletion
  becomes "unspelling", a small invented verb that makes the act physical.
- The closing turn is the poem's argument: the unsent message "reads me back"
  — the bravest thing almost said, the truest thing never done. That reversal
  is the original angle; most entries about unsent messages end in regret,
  this one ends in the message judging its writer.

## Why this fits the judging
1. Feeling first: every image is the unsent moment, not a summary of it.
2. Craft: concrete images, controlled line breaks, sound ("blinked / gone",
   "letter by letter / unspelling / unfeel").
3. Originality: the lighthouse, the small moon, unspelling, and the final
   reversal are fresh phrasings, not stock lines about missing someone.
4. Theme: the whole poem is the last message never sent, from the 2 a.m.
   draft to the silence where the words should be.

## The program
`main.py` (Python 3.13, standard library only) holds the poem as one string
constant and writes it, stripped plus a trailing newline, to
`/output/entry.txt`. It asserts the length is within 1–1000 characters
before writing, creates the output directory if needed, uses no network,
reads no outside file, and is fully deterministic — the same poem on every
run. Verified locally: `python3 main.py` produces a 637-byte UTF-8
`entry.txt` containing exactly the poem.

## Risks
- The gate counts characters, not words: the poem is deliberately short
  (637) so it passes even with the trailing newline.
- A judge that prefers longer, more ornate poems could mark this down; the
  bet is that compression and one strong reversal beat length, since the
  rules say length for its own sake does not count.
