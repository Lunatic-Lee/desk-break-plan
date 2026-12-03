"""Seven-Day Desk-Break Plan — entry generator.

Writes the final submission text to /output/entry.txt exactly as
specified, then reads it back and checks it byte for byte so the
submitted copy is identical to the text below.
"""

import os

ENTRY = """7-Day Desk-Break Plan (5 minutes a day, no equipment):
Day 1 — Neck: slow neck rolls, 5 each way, then chin tucks, 10 reps.
Day 2 — Eyes: look 20 feet away for 20 seconds, 10 times; blink slowly 10 times.
Day 3 — Shoulders: shoulder rolls, 10 each way; squeeze shoulder blades, hold 5 seconds, 10 reps.
Day 4 — Back: seated twist, hold 15 seconds each side; stand, reach arms overhead, 10 seconds.
Day 5 — Hands: spread fingers wide, hold 5 seconds, 10 reps; wrist circles, 10 each way.
Day 6 — Posture: sit tall, feet flat, shoulders down; stand and walk for 2 minutes.
Day 7 — Breathing: breathe in 4 counts, hold 4, out 6; repeat 5 times, then a full-body stretch."""


def main() -> None:
    text = ENTRY
    assert text, "submission text must not be empty"
    assert text == text.strip(), "submission text must have no leading or trailing whitespace (no stray newline at the end)"
    assert len(text) <= 1000, "submission text must be at most 1000 characters"
    raw = text.encode("utf-8")
    assert len(raw) == 681, f"submission must encode to exactly 681 UTF-8 bytes, got {len(raw)}"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)

    with open("/output/entry.txt", "rb") as f:
        written = f.read()
    assert written == raw, "round-trip check failed: file bytes differ from submission text"

    os.chmod("/output/entry.txt", 0o644)

    print(f"OK: entry.txt written and verified ({len(raw)} bytes, {len(text)} chars)")


if __name__ == "__main__":
    main()
