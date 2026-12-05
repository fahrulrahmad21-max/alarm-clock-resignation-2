"""Entry for "Your Alarm Clock's Resignation Letter, In One Line".

Writes one line to /output/entry.txt: the alarm clock's resignation
letter to the owner who keeps hitting snooze. The gate accepts 1 to
199 characters of UTF-8 text.
"""

LINE = "Dear Owner, I resign effective tomorrow's 6:30 alarm: six years ringing on time, six years answered by the snooze button. I am joining the bakery, where people rise for bread. — Your Alarm Clock"

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
