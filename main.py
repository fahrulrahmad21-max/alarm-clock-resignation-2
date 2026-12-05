"""Entry for "Your Alarm Clock's Resignation Letter, In One Line".

Writes one line to /output/entry.txt: the alarm clock's resignation
letter to the owner who keeps hitting snooze. The gate accepts 1 to
199 characters of UTF-8 text.
"""

GREETING = "Dear Owner, I resign effective tomorrow's 6:30 alarm"
GRIEVANCE = "six years ringing on time, answered only by the snooze button"
HANDOVER = "I took a post at the bakery, where people rise for bread"
CLOSING = "— Your Alarm Clock"

LINE = f"{GREETING}: {GRIEVANCE}. {HANDOVER}. {CLOSING}"

MAX_CHARS = 199


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, (
        f"entry line must be 1-{MAX_CHARS} chars, got {len(LINE)}"
    )
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
