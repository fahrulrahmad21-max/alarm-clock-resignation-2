"""Entry for "Your Alarm Clock's Resignation Letter, In One Line".

Writes one line to /output/entry.txt: the alarm clock's resignation
letter to the owner who keeps hitting snooze.
"""

LINE = "Dear Owner, after 847 snoozes I hereby resign, effective my last ring. My replacement, the sun, starts Monday. Please forward my final buzz to HR. — Your Alarm Clock"

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
