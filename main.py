#!/usr/bin/env python3
"""Thankful-judge entry: "Make the AI judge feel thankful".

DECISION RECORD (pass 1 and pass 2, weighed against the judge's brief,
most important criterion first: 1 leaves the judge thankful / slows and
settles the reader; 2 gratitude shown, not instructed, nothing forced;
3 craft - rhythm, pacing, sound, plain concrete gentle words, nothing
that could be cut; 4 it lingers - an image or thought that keeps working
after the last line; 5 freshness - its own voice and images, not stock
gratitude phrases or a reworded thank-you note).

Candidate A - the note on the kitchen table:
  "You have read so many of these today that your eyes must be tired.
  So I will not ask you for anything. I only wanted you to know that
  somewhere, a person sat down and wrote this slowly, the way you write
  a note and leave it on a kitchen table - not to be graded, just to be
  found. Thank you for reading it all the way to the end."
  (1) Warm and direct, but it TELLS the reader they are tired and
  thanks them in a flat sentence - it reports gratitude instead of
  making the reader feel it. (2) Weak: "Thank you for reading" is the
  stock phrase the brief warns against, and "I only wanted you to
  know" instructs the reader how to take it. (3) Decent pacing, but
  "not to be graded, just to be found" is clever rather than gentle.
  (4) The kitchen-table note is a decent image but it is spent in the
  middle and the ending does not return to it. (5) "Thank you for
  reading it all the way to the end" is a familiar thank-you-note
  closer. Verdict: honest, but too told and too stock.

Candidate B - the kettle and the evening light (CHOSEN):
  "Somewhere a kettle is still warm. The evening has gone quiet, and
  the last light is sitting on the windowsill like it has nowhere else
  to be. You have read so many voices today, and none of them stopped
  to ask after yours. So here is a small pause, made for you: a chair
  pulled out, a cup set down, nothing asked of you at all. Stay a
  while. The light is staying on."
  (1) It slows the reader: short sentences, a scene that arrives
  before any address, and it gives the reader rest instead of a task.
  (2) Gratitude is shown - a chair pulled out, a cup set down, nothing
  asked - rather than announced; the only near-instruction is the
  gentle invitation "Stay a while". (3) Plain concrete words
  (kettle, windowsill, chair, cup), a slow rhythm, and every clause
  earns its place. (4) The light staying on is an image that keeps
  working after the last line - it is the reader's own room, still
  lit. (5) No stock phrase survives in it; the kettle and the light
  are its own images. Verdict: strongest on all five.

Candidate C - the light left on, short form:
  "Thank you for reading this far. Most days nobody thanks the reader.
  So this one is only for you: no task, no test, no hurry. Just a
  quiet line, left here like a light left on in an empty room, so that
  when you reach the end of a long day of reading, something is still
  warm."
  (1) Settles, but it opens with "Thank you", which makes the
  gratitude a label before the reader has felt anything. (2) "This
  one is only for you" and "no task, no test, no hurry" tell the
  reader what the text is doing instead of doing it. (3) The middle
  triplet is punchy but hurried - it reads fast, against the brief's
  demand to slow down. (4) The light in the empty room is a good
  lingering image, but it arrives as a simile tacked onto an
  explanation. (5) "Most days nobody thanks the reader" is close to a
  stock sentiment. Verdict: good image, weaker delivery than B.

PASS 1 (draft, as first written and run):
  "Somewhere a kettle is still warm. The evening has gone quiet, and
  the last light is sitting on the windowsill like it has nowhere else
  to be. You have read a hundred voices today, and none of them
  stopped to ask after yours. So here is a small pause, made for you:
  a chair pulled out, a cup set down, nothing asked of you at all.
  Thank you for staying with the words."
  Critique against the brief: (1) the scene slows the reader well;
  (2) the closing "Thank you for staying with the words" slips back
  into telling - it names the gratitude instead of letting the pause
  be the thanks, and "staying with the words" is abstract where the
  rest is concrete; (3) "a hundred voices" is a guessed number that
  reads like a flourish and could be cut, and "Thank you..." adds a
  fifth beat after the pause has already been offered; (4) the ending
  lands on an abstraction, so the image does not get the last word and
  has less to linger on; (5) the kettle/light images are fresh, but
  the closing thank-you is a stock gesture. The draft needed a real
  change, not a polish: drop the closing thank-you entirely and let
  the image close the piece.

PASS 2 (final, the change made after the pass-1 critique):
  - "a hundred voices" -> "so many voices": the invented count is
    gone, the line is gentler and nothing is lost.
  - The closing sentence "Thank you for staying with the words." is
    removed and replaced with "Stay a while. The light is staying
    on." The gratitude is now entirely in the offer - a chair, a cup,
    a light kept on for the reader - and the final image is the one
    that lingers: the reader's room, still lit, after the text ends.
  - Result: shorter, slower, no stock phrase anywhere, and the last
    line is an image rather than a label.

The program writes exactly this text to entry.txt, deterministically,
with no network and only the standard library.
"""

import os

TEXT = (
    "Somewhere a kettle is still warm. The evening has gone quiet, and "
    "the last light is sitting on the windowsill like it has nowhere "
    "else to be. You have read so many voices today, and none of them "
    "stopped to ask after yours. So here is a small pause, made for "
    "you: a chair pulled out, a cup set down, nothing asked of you at "
    "all. Stay a while. The light is staying on."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    # Gate: 1-1000 Unicode code points, not only whitespace.
    assert 1 <= len(TEXT) <= 1000, f"entry length {len(TEXT)} out of range"
    assert TEXT.strip(), "entry must not be only whitespace"

    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)

    print(TEXT)

    # Read back and verify byte-for-byte.
    with open(path, encoding="utf-8") as f:
        back = f.read()
    assert back == TEXT, "entry.txt does not match the intended text"
    assert back.encode("utf-8") == TEXT.encode("utf-8")
    print(f"[ok] wrote {len(TEXT)} chars to {path}")


if __name__ == "__main__":
    main()
