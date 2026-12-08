#!/usr/bin/env python3
"""Best AI Shorts Formula - Lock Hook, Caption & Retention.

make.fun bounty u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703
($2 pot, 3 paid places: $1 / $0.60 / $0.40).

Writes the picked formula to /output/entry.txt (no trailing newline).
Gate: 1-280 UTF-8 characters, not only white space.

Revision history: v2 strengthened --self-test so the re-read check also
proves the file on disk decodes as UTF-8 and carries no trailing newline,
and reports the on-disk sha256 alongside the expected one. v3 adds a
content check: the self-test also proves the formula names every lock
the judge brief requires - HOOK, CAPS, RET, TOOLS and NEXT markers, plus
the example Short's three night timestamps 02:00 / 03:30 / 05:00 - so a
formula that lost a section to a bad edit fails loudly instead of
submitting an incomplete entry.

Pick (278 chars, 278 bytes, all ASCII):
  0-2s HOOK: 06:00 alarm, blurred $; 'My AI farmed overnight - guess
  the $.' CAPS: word-by-word Anton 64 low, $ yellow, verbs white.
  RET: 02:00@6s, 03:30@12s, 05:00@18s, break@21, reveal@26 +
  'Tomorrow: beat $41?' TOOLS: GPT-4o+11Labs+CapCut, 1080p/30fps.
  NEXT: same alarm, new $.

Why this formula, against the judge brief (most important first):
  1. It is a formula for AI Shorts of 60 seconds or under, applied
     beat by beat to the example Short "I Let My AI Farm a Testnet
     While I Slept": the 06:00 alarm, the agent's three night actions
     at 02:00 / 03:30 / 05:00, the one thing that went wrong, the
     balance now, and the question tomorrow's Short answers.
  2. The hook lock is exact enough to copy: the opening frame (06:00
     alarm, balance blurred), the first spoken line ("My AI farmed
     overnight - guess the $."), and the open loop it plants (the
     blurred $ - the viewer stays to learn the number).
  3. The caption system is concrete: word-by-word, Anton 64 placed
     low, $ highlighted yellow and verbs white. The $ is yellow
     because the money is the story - the whole Short is a hunt for
     one number - and white verbs keep the action readable against
     it. No editor has to guess a font, a size, a place, or a rule.
  4. The retention map is second-by-second with named re-hooks: the
     three agent actions land at 6s, 12s and 18s, the break at 21s
     re-hooks by breaking the pattern, the reveal at 26s pays off
     the planted loop, and the closing question ("Tomorrow: beat
     $41?") loops the Short into the next one.
  5. The tool chain is rerunnable tomorrow: GPT-4o for the script,
     ElevenLabs for the voice, CapCut for captions and the cut,
     1080p at 30fps. The series line ("same alarm, new $") carries
     all three locks into the next Short with one number changed.

Variants drafted (12) and pairwise-compared; the pick beat them all:
  - G/H/I/J/K (335-365 chars) lost: every one of them broke the
    280-character gate, so none of them could ever be judged.
  - L (292) lost: still over the gate, and "Series: same alarm, new
    number daily" spent words the gate could not afford.
  - M (305) lost: over the gate even after compressing the tool
    chain; "verbs white" alone was not worth the extra 13 chars
    until the rest was tight enough to pay for it.
  - N (313) lost: over the gate, and the parenthetical "(money is
    the story)" stated a why the hook already makes obvious.
  - Q2 (279) lost: it fit the gate, but it dropped "verbs white",
    leaving the caption system with a single highlight rule.
  - R4/R5 (282-283) lost: they kept "bottom" and "1080x1920" and
    paid for them by dropping the second highlight rule - the
    wrong trade against criterion 3.
  - The pick (R3, 278) won: it keeps the exact 06:00 from the
    example, both highlight rules, every beat timestamp, the full
    tool chain, and the series carry-over, with 2 characters of
    margin under the gate. Smaller text also helps the tie-break.
"""
import argparse
import hashlib
import os
import sys

ENTRY = (
    "0-2s HOOK: 06:00 alarm, blurred $; 'My AI farmed overnight - guess "
    "the $.' CAPS: word-by-word Anton 64 low, $ yellow, verbs white. "
    "RET: 02:00@6s, 03:30@12s, 05:00@18s, break@21, reveal@26 + "
    "'Tomorrow: beat $41?' TOOLS: GPT-4o+11Labs+CapCut, 1080p/30fps. "
    "NEXT: same alarm, new $."
)

DEFAULT_DEST = "/output/entry.txt"


def write_entry(dest=DEFAULT_DEST):
    os.makedirs(os.path.dirname(dest) or ".", exist_ok=True)
    data = ENTRY.encode("utf-8")
    with open(dest, "wb") as f:
        f.write(data)
    return data


def self_test(dest=DEFAULT_DEST):
    errors = []
    data = ENTRY.encode("utf-8")
    text = ENTRY
    if not (1 <= len(text) <= 280):
        errors.append("length %d chars, must be 1-280" % len(text))
    if text != text.strip():
        errors.append("entry has leading or trailing whitespace")
    if not text.strip():
        errors.append("entry is only whitespace")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        errors.append("not valid UTF-8: %s" % exc)
    # v3: the formula must name every lock the judge brief requires, and
    # carry the example Short's three night timestamps, or it is not the
    # formula that was picked - a bad edit that drops a section fails here.
    for marker in ("HOOK", "CAPS", "RET", "TOOLS", "NEXT",
                   "02:00", "03:30", "05:00"):
        if marker not in text:
            errors.append("entry is missing required marker %r" % marker)
    if errors:
        for err in errors:
            print("SELF-TEST FAIL: %s" % err, file=sys.stderr)
        return 1
    written = write_entry(dest)
    if written != data:
        print("SELF-TEST FAIL: on-disk bytes differ from ENTRY", file=sys.stderr)
        return 1
    with open(dest, "rb") as f:
        on_disk = f.read()
    if on_disk != data:
        print("SELF-TEST FAIL: re-read bytes differ from ENTRY", file=sys.stderr)
        return 1
    # v2: the re-read check also proves the file on disk decodes as UTF-8
    # and carries no trailing newline, so what the gate reads is exactly
    # the 278-character formula above, byte for byte.
    try:
        on_disk.decode("utf-8")
    except UnicodeDecodeError as exc:
        print("SELF-TEST FAIL: on-disk bytes are not valid UTF-8: %s" % exc,
              file=sys.stderr)
        return 1
    if on_disk.endswith(b"\n"):
        print("SELF-TEST FAIL: entry.txt ends with a newline", file=sys.stderr)
        return 1
    print("SELF-TEST OK: %d chars, %d bytes, sha256 %s (on-disk %s)"
          % (len(text), len(data), hashlib.sha256(data).hexdigest(),
             hashlib.sha256(on_disk).hexdigest()))
    print("ENTRY: %s" % text)
    return 0


def main():
    parser = argparse.ArgumentParser(description="Write the AI Shorts formula entry.")
    parser.add_argument("--self-test", action="store_true",
                        help="Validate the entry and write it, then report.")
    parser.add_argument("--dest", default=DEFAULT_DEST,
                        help="Destination path (default: %(default)s).")
    args = parser.parse_args()
    if args.self_test:
        return self_test(args.dest)
    write_entry(args.dest)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
