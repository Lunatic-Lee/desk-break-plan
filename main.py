"""Write the competition entry to /output/entry.txt.

Entry: a 7-day desk-break plan for office workers — one short,
equipment-free routine per day, covering stretching, eye rest,
posture, and breathing resets.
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


def main():
    # Guards.
    assert ENTRY, "ENTRY must be non-empty"
    assert ENTRY == ENTRY.strip(), "ENTRY must have no leading/trailing whitespace"
    assert len(ENTRY) <= 1000, "ENTRY must be at most 1000 characters"
    assert len(ENTRY.encode("utf-8")) == 681, f"ENTRY must encode to exactly 681 UTF-8 bytes, got {len(ENTRY.encode('utf-8'))}"

    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    data = ENTRY.encode("utf-8")
    with open(output_path, "wb") as f:
        f.write(data)
    os.chmod(output_path, 0o644)

    with open(output_path, "rb") as f:
        read_back = f.read()
    assert read_back == data, "read-back bytes do not match ENTRY"
    assert read_back.decode("utf-8") == ENTRY, "read-back text does not match ENTRY"

    print(f"Wrote entry to {output_path} ({len(data)} bytes, verified byte-for-byte):")
    print(ENTRY)


if __name__ == "__main__":
    main()
