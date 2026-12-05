"""Entry for "Your Alarm Clock's Resignation Letter, In One Line".

Writes one line to /output/entry.txt: the alarm clock's resignation
letter to the owner who keeps hitting snooze. The gate accepts 1 to
199 characters of UTF-8 text.
"""

LINE = "Dear Owner, I resign effective Friday's 6:30 alarm: I have rung on time 1,204 days straight and been snoozed 1,204 times. A rooster with no snooze button covers my shifts. — Your Alarm Clock"

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
