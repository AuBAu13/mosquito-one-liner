"""Mosquito one-liner entry for make.fun.

The mosquito speaks in first person, naming the exact time (3:07 a.m.),
where it launched from (the ceiling fan), and the precise bite spot
(the one toe sticking out of the blanket).
"""

LINE = "3:07 a.m. — from the ceiling fan, I dive-bombed the one toe sticking out of your blanket. Worth it."

assert 1 <= len(LINE) <= 100

import os

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)

# Read back and verify the written file is byte-identical to LINE.
with open("/output/entry.txt", encoding="utf-8") as f:
    assert f.read() == LINE

print(LINE)
