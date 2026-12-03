"""Seven-Day Desk-Break Plan -- make.fun entry.

Writes one short seven-day desk-break plan for office workers to
/output/entry.txt. The plan is a fixed text: one routine per day of five
minutes or less, no equipment, every day covering a stretch, eye rest
(gaze), posture (sit tall) and a breathing reset. Every movement is gentle
and seated/standing at the desk -- no bouncing, no forcing, no pulling on
the head, no full neck circles, no hyperextension -- so an ordinary office
worker can follow it cold. Deterministic: the same bytes on every run.
"""

import os

ENTRY_TEXT = (
    "7-DAY DESK-BREAK PLAN: 5 min/day, no equipment. Each day: stretch, gaze, sit tall, breath. "
    "Gaze = look 6m away 20s. Breath = in 4s, out 6s x5. Gentle; stop if it hurts.\n"
    "Day 1 10:00 neck & shoulders 4m: chin tucks 8x5s; ear-to-shoulder 15s/side, hands off; shoulder rolls x8; gaze; breath.\n"
    "Day 2 11:00 eyes 4m: gaze x3, blink slowly 10x; gaze left/right 5s x4; chin tucks 5x5s; breath.\n"
    "Day 3 14:00 back & chest 4m: shoulder squeeze 8x5s; hands behind back, lift 15s x2; seated twist 15s/side; gaze; breath.\n"
    "Day 4 15:00 wrists 4m: wrist circles 10x/way; prayer stretch 15s; finger spreads 10x; forearm stretch 15s/arm; gaze; breath.\n"
    "Day 5 10:00 low back & hips 4m: seated cat-cow x6 slow; seated twist 15s/side; side bend 15s/side; march 30s; gaze; breath.\n"
    "Day 6 11:00 legs 4m: calf raises 12x; ankle circles 8x/side; march 30s; leg straighten 5s x6/side; gaze; breath.\n"
    "Day 7 16:00 full reset 5m: chin tucks 5x5s; shoulder rolls x8; seated twist 15s/side; calf raises 10x; gaze x2; breath x6."
)


def validate(text: str) -> None:
    """Self-check the plan against the brief before writing it out."""
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} chars, gate needs 1-1000"
    assert text.strip(), "entry must not be only whitespace"
    days = [line for line in text.split("\n") if line.startswith("Day ")]
    assert len(days) == 7, f"plan needs 7 days, found {len(days)}"
    for line in days:
        assert "gaze" in line and "breath" in line, f"day missing gaze/breath: {line[:40]}"
        assert " 4m:" in line or " 5m:" in line, f"day missing minute budget: {line[:40]}"
    for unsafe in ("neck circle", "bounce", "force", "pull your head"):
        assert unsafe not in text.lower(), f"unsafe wording present: {unsafe}"


def main() -> None:
    text = ENTRY_TEXT
    validate(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)
    with open("/output/entry.txt", encoding="utf-8", newline="") as f:
        assert f.read() == text, "written entry does not match the plan"
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
